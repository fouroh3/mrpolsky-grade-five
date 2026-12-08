"""Publish the production build in dist/ to the live GoDaddy site over FTPS. ADD-ONLY and dry-run by default.

    python3 scripts/publish_ftps.py            # dry run: prints the plan, touches nothing, needs no password
    python3 scripts/publish_ftps.py --go       # real upload (needs G5_FTP_HOST, G5_FTP_USER, G5_FTP_PASS; optional G5_FTP_DIR, G5_FTP_PORT)

What it does, in order (real run):
  1. re-runs tools/prepublish_check.py and stops if anything fails
  2. backs up every live file it is about to replace into backup/ (kept as a workflow artifact)
  3. uploads every file in dist/publish-manifest.json, .htaccess LAST so redirects only switch on once the pages exist
  4. deletes ONLY the private files listed under `gone` in content/redirects.json
What it never does: delete anything else, upload review-only pages, or touch any ewExternalFiles/ folder (Mr. Polsky's old PDFs and images live there and lessons link them).
"""
import ftplib, json, os, subprocess, sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
BACKUP = ROOT / 'backup'
PROTECTED = 'ewExternalFiles'

def plan():
    files = json.loads((DIST / 'publish-manifest.json').read_text())
    bad = [f for f in files if PROTECTED in f.split('/')]
    if bad:
        sys.exit(f'refusing: manifest contains protected old-file paths: {bad[:3]}')
    files = sorted(files, key=lambda f: (f == '.htaccess', f))   # .htaccess last
    gone = [unquote(g) for g in json.loads((ROOT / 'content/redirects.json').read_text())['gone']]
    return files, gone

def ensure_dir(ftp, remote_dir):
    parts = [p for p in remote_dir.split('/') if p]
    ftp.cwd(ROOT_DIR)
    for p in parts:
        try:
            ftp.cwd(p)
        except ftplib.error_perm:
            ftp.mkd(p)
            ftp.cwd(p)

def main():
    go = '--go' in sys.argv
    files, gone = plan()
    total = sum((DIST / f).stat().st_size for f in files)
    print(f'{"LIVE" if go else "DRY RUN"}: {len(files)} files ({total / 1e6:.1f} MB) to upload, {len(gone)} private files to delete if present')
    if not go:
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
    global ROOT_DIR
    host, user, pw = (os.environ.get(k) for k in ('G5_FTP_HOST', 'G5_FTP_USER', 'G5_FTP_PASS'))
    if not (host and user and pw):
        sys.exit('missing G5_FTP_HOST / G5_FTP_USER / G5_FTP_PASS')
    ftp = ftplib.FTP_TLS()
    ftp.connect(host, int(os.environ.get('G5_FTP_PORT', '21')), timeout=60)
    ftp.login(user, pw)
    ftp.prot_p()
    ROOT_DIR = os.environ.get('G5_FTP_DIR', '/')
    ftp.cwd(ROOT_DIR)
    backed = 0
    for f in files:
        dest = BACKUP / f
        try:
            ftp.cwd(ROOT_DIR)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with open(dest, 'wb') as fh:
                ftp.retrbinary('RETR ' + f, fh.write)
            backed += 1
        except ftplib.error_perm:
            dest.unlink(missing_ok=True)   # not on the server yet
    print(f'backed up {backed} existing files to backup/')
    for i, f in enumerate(files, 1):
        d = os.path.dirname(f)
        ensure_dir(ftp, d)
        with open(DIST / f, 'rb') as fh:
            ftp.storbinary('STOR ' + os.path.basename(f), fh)
        if i % 100 == 0:
            print(f'  uploaded {i}/{len(files)}')
    print(f'uploaded {len(files)} files')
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
    (ROOT / 'publish-log.json').write_text(json.dumps({'uploaded': len(files), 'backed_up': backed, 'deleted_private': deleted}, indent=1))

main()
