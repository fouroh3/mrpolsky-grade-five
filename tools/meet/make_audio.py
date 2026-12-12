"""Pre-generate narration MP3s for "Meet the people" chats with Kokoro (free, Apache-2.0, runs offline).
  python3 tools/meet/make_audio.py gen MODEL.onnx VOICES.bin SHARD NSHARDS   # makes missing MP3s (shard for parallel runs)
  python3 tools/meet/make_audio.py json                                       # writes voice.audio / voice.kokoro into content/units
MP3s: site/assets/audio/meet/<slug>/intro.mp3 and <n>.mp3 (n = question index). Voices are chosen in voice_cast.py.
The page plays the MP3 and falls back to the browser voice if it cannot."""
import json, pathlib, glob, subprocess, sys, re, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from voice_cast import CAST, resolved
RES = resolved()
R = pathlib.Path(__file__).resolve().parents[2]
def slugify(s): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip('-')
def people():
    seen = {}; out = []
    for f in sorted(glob.glob(str(R / 'content/units/*.json'))):
        d = json.loads(open(f, encoding='utf-8').read())
        for l in d.get('lessons', []):
            for c in l.get('meet') or []:
                if isinstance(c, dict) and 'qa' in c: out.append((f, l, c))
    cnt = {}
    for _, _, c in out: cnt[c['name']] = cnt.get(c['name'], 0) + 1
    return [(f, c, slugify(c['name']) if cnt[c['name']] == 1 else slugify(c['name']) + '-' + slugify(l.get('slug') or pathlib.Path(l.get('path', 'x')).stem)) for f, l, c in out]
def gen():
    from kokoro_onnx import Kokoro
    import soundfile as sf
    k = Kokoro(sys.argv[2], sys.argv[3]); sh, n = int(sys.argv[4]), int(sys.argv[5])
    for i, (f, c, slug) in enumerate(people()):
        if i % n != sh or c['name'] not in CAST: continue
        v, sp, st, _lab = RES[c['name']]; out = R / 'site/assets/audio/meet' / slug; out.mkdir(parents=True, exist_ok=True)
        for name, text in [('intro', c['intro'])] + [(str(j), x['a']) for j, x in enumerate(c['qa'])]:
            if (out / (name + '.mp3')).exists(): continue
            vv = v if isinstance(v, str) else k.get_voice_style(v[0]) * v[2] + k.get_voice_style(v[1]) * (1 - v[2])
            a, rate = k.create(re.sub(r'\s+', ' ', text).strip(), voice=vv, speed=sp, lang='en-gb' if (v if isinstance(v, str) else v[0])[0] == 'b' else 'en-us')
            wav = out / (name + '.wav'); sf.write(wav, a, rate)
            af = ['-af', f'asetrate={rate * 2 ** (st / 12):.0f},aresample={rate},atempo={1 / 2 ** (st / 12):.5f}'] if st else []
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, *af, '-ac', '1', '-codec:a', 'libmp3lame', '-b:a', '40k', out / (name + '.mp3')], check=True); wav.unlink()
        print('done', slug, flush=True)
def write_json():
    by = {}
    for f, c, slug in people():
        if c['name'] in CAST and (R / 'site/assets/audio/meet' / slug / 'intro.mp3').exists(): by.setdefault(f, []).append((c, slug))
    for f in set(f for f, c, slug in people() if c['name'] not in CAST and c.get('voice', {}).get('audio')): by.setdefault(f, [])
    for f, items in by.items():
        s = open(f, encoding='utf-8').read(); d = json.loads(s); fmt = None
        for ind in (1, 2):
            for nl in ('', '\n'):
                for ea in (False, True):
                    if json.dumps(json.loads(s), indent=ind, ensure_ascii=ea) + nl == s: fmt = (ind, nl, ea)
        assert fmt, f
        mp = {(c['name'], c['intro']): slug for c, slug in items}
        for l in d.get('lessons', []):
            for c in l.get('meet') or []:
                if isinstance(c, dict) and c.get('name') not in CAST and c.get('voice', {}).get('audio'):
                    c['voice'].pop('audio'); c['voice'].pop('kokoro', None)
                if isinstance(c, dict) and (c.get('name'), c.get('intro')) in mp:
                    c.setdefault('voice', {}).update({'audio': mp[(c['name'], c['intro'])], 'kokoro': RES[c['name']][3]})
        open(f, 'w', encoding='utf-8').write(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[2]) + fmt[1])
        print('json', pathlib.Path(f).name, len(items))
{'gen': gen, 'json': write_json}[sys.argv[1]]()
