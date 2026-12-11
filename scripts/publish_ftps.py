"""Publish the production build in dist/ to the live GoDaddy site over FTPS. ADD-ONLY and dry-run by default.

    python3 scripts/publish_ftps.py            # dry run: prints the plan, touches nothing, needs no password
    python3 scripts/publish_ftps.py --go       # real upload (needs G5_FTP_HOST, G5_FTP_USER, G5_FTP_PASS; optional G5_FTP_DIR, G5_FTP_PORT)

What it does, in order (real run):
  1. re-runs tools/prepublish_check.py and stops if anything fails
  2. backs up every live file it is about to replace into backup/ (kept as a workflow artifact)
  3. uploads ONLY the files that changed since the last publish (compared by SHA-256 against .g5-publish-state.json, which this script keeps
     in the site folder); the first publish, or a missing state file, uploads everything. .htaccess goes LAST so redirects only switch on once the pages exist
  4. deletes ONLY the private files listed under `gone` in content/redirects.json
What it never does: delete anything else, upload review-only pages, or touch any ewExternalFiles/ folder (Mr. Polsky's old PDFs and images live there and lessons link them).
"""
import ftplib, hashlib, io, json, os, subprocess, sys, threading
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
BACKUP = ROOT / 'backup'
PROTECTED = 'ewExternalFiles'
STATE = '.g5-publish-state.json'

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def read_state(ftp):
    buf = io.BytesIO()
    try:
        ftp.cwd(ROOT_DIR)
        ftp.retrbinary('RETR ' + STATE, buf.write)
        return json.loads(buf.getvalue())
    except Exception:
        return None   # no state yet: treat everything as changed


def plan():
    files = json.loads((DIST / 'publish-manifest.json').read_text())
    bad = [f for f in files if PROTECTED in f.split('/')]
    if bad:
        sys.exit(f'refusing: manifest contains protected old-file paths: {bad[:3]}')
    files = sorted(files, key=lambda f: (f == '.htaccess', f))   # .htaccess last
    gone = [unquote(g) for g in json.loads((ROOT / 'content/redirects.json').read_text())['gone']]
    return files, gone

_cur = {'dir': None}
_made = set()

def ensure_dir(ftp, remote_dir, cur=None):
    """Move into remote_dir, creating folders as needed. Only talks to the server when the folder changes."""
    cur = _cur if cur is None else cur
    if cur['dir'] == remote_dir:
        return
    parts = [p for p in remote_dir.split('/') if p]
    ftp.cwd(ROOT_DIR)
    path = ''
    for p in parts:
        path += '/' + p
        try:
            ftp.cwd(p)
        except ftplib.error_perm:
            try:
                ftp.mkd(p)
            except ftplib.error_perm:   # another worker made it a moment ago
                pass
            ftp.cwd(p)
    cur['dir'] = remote_dir

def save_state(ftp, state):
    try:
        ftp.cwd(ROOT_DIR)
        _cur['dir'] = None
        ftp.storbinary('STOR ' + STATE, io.BytesIO(json.dumps(state, sort_keys=True).encode()))
    except Exception as ex:
        print('could not save publish state:', ex)

def connect():
    global ROOT_DIR
    host, user, pw = (os.environ.get(k) for k in ('G5_FTP_HOST', 'G5_FTP_USER', 'G5_FTP_PASS'))
    if not (host and user and pw):
        return None
    plain = bool(os.environ.get('G5_FTP_PLAIN'))   # test servers only
    ftp = ftplib.FTP() if plain else ftplib.FTP_TLS()
    ftp.connect(host, int(os.environ.get('G5_FTP_PORT', '21')), timeout=60)
    ftp.login(user, pw)
    if not plain:
        ftp.prot_p()
    ROOT_DIR = os.environ.get('G5_FTP_DIR', '/')
    ftp.cwd(ROOT_DIR)
    return ftp

def main():
    go = '--go' in sys.argv
    files, gone = plan()
    total = sum((DIST / f).stat().st_size for f in files)
    print(f'{"LIVE" if go else "DRY RUN"}: {len(files)} files ({total / 1e6:.1f} MB) to upload, {len(gone)} private files to delete if present')
    if not go:
        ftp = connect()   # read-only: only reads the state file
        if ftp:
            state = read_state(ftp)
            ftp.quit()
            if state is None:
                print('No publish state on the server yet: the first publish uploads everything.')
            else:
                ch = [f for f in files if state.get(f) != sha(DIST / f)]
                print(f'Incremental: {len(ch)} of {len(files)} files changed since the last publish.')
                for f in ch[:30]:
                    print('  changed', f)
                print('Nothing was changed.')
                return
        for f in files[:15]:
            print('  upload', f)
        print('  ...')
        for g in gone:
            print('  delete (private, only if present)', g)
        print('Nothing was changed. Run with --go and the G5_FTP_* secrets to publish.')
        return
    r = subprocess.run([sys.executable, str(ROOT / 'tools/prepublish_check.py')])
    if r.returncode:
        sys.exit('pre-publish checks failed; nothing uploaded')
    ftp = connect()
    if not ftp:
        sys.exit('missing G5_FTP_HOST / G5_FTP_USER / G5_FTP_PASS')
    state = read_state(ftp)
    local = {f: sha(DIST / f) for f in files}
    todo = [f for f in files if state is None or state.get(f) != local[f]]
    print(f'{"first publish: uploading everything" if state is None else "incremental"}: {len(todo)} of {len(files)} files to upload')
    new_state = dict(state or {})
    backed = 0
    lock = threading.Lock()
    workers = max(1, int(os.environ.get('G5_FTP_WORKERS', '6')))
    last = [f for f in todo if f == '.htaccess']   # redirects switch on only after every page exists
    body = [f for f in todo if f != '.htaccess']
    chunks = [body[i::workers] for i in range(workers)]   # round-robin keeps each worker's folder changes few enough

    def work(chunk):
        nonlocal backed
        conn = connect()
        cur = {'dir': None}
        for f in chunk:
            dest = BACKUP / f
            try:
                dest.parent.mkdir(parents=True, exist_ok=True)
                ensure_dir(conn, os.path.dirname(f), cur)
                with open(dest, 'wb') as fh:
                    conn.retrbinary('RETR ' + os.path.basename(f), fh.write)
                with lock:
                    backed += 1
            except ftplib.error_perm:
                dest.unlink(missing_ok=True)   # not on the server yet
            ensure_dir(conn, os.path.dirname(f), cur)
            with open(DIST / f, 'rb') as fh:
                conn.storbinary('STOR ' + os.path.basename(f), fh)
            with lock:
                new_state[f] = local[f]
        conn.quit()

    try:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for fut in [pool.submit(work, c) for c in chunks if c]:
                fut.result()
        if last:
            work(last)
    finally:   # keep progress even if a connection drops, so the next run resumes
        try:
            ftp.voidcmd('NOOP')
        except Exception:   # this control connection sat idle while the workers ran
            _cur['dir'] = None
            ftp = connect()
        save_state(ftp, new_state)
    print(f'backed up {backed} existing files to backup/')
    print(f'uploaded {len(todo)} files')
    deleted = []
    for g in gone:
        try:
            ftp.cwd(ROOT_DIR)
            ftp.delete(g)
            deleted.append(g)
        except ftplib.error_perm:
            pass   # already gone
    print(f'deleted {len(deleted)} private files: {deleted}')
    ftp.quit()
    (ROOT / 'publish-log.json').write_text(json.dumps({'uploaded': len(todo), 'backed_up': backed, 'deleted_private': deleted}, indent=1))

main()
