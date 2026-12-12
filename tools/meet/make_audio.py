"""Pre-generate narration MP3s for "Meet the people" chats with Kokoro (free, Apache-2.0, runs offline).
Run: python3 tools/meet/make_audio.py MODEL.onnx VOICES.bin [name ...]
Writes site/assets/audio/meet/<slug>/intro.mp3 and <n>.mp3 (n = question index) and sets
voice.audio = <slug> plus voice.kokoro on the character in content/units/*.json.
The page plays the MP3 when it exists and falls back to the browser voice otherwise."""
import json, pathlib, glob, subprocess, sys, re
R = pathlib.Path(__file__).resolve().parents[2]
# name -> (kokoro voice, speed, slug). Voices: a=American, b=British; f/m = female/male.
# Choice notes: Kokoro has no style prompt, only preset voices, so match sex, age, pitch and accent; check pitch with librosa.pyin.
# Hopper: af_nicole is breathy and slow (155 Hz, 13.9 s for a test line), so use af_alloy (141 Hz, brisk and firm): she was a Navy rear admiral known for crisp, dry speech.
VOICES = {
 'Grace Hopper': ('af_alloy', 1.05, 'grace-hopper'),
 'Benjamin Franklin': ('am_michael', .92, 'benjamin-franklin'),
 'Ahmes the scribe': ('bm_lewis', .92, 'ahmes'),
}
def main():
    from kokoro_onnx import Kokoro
    import soundfile as sf, numpy as np
    k = Kokoro(sys.argv[1], sys.argv[2]); only = sys.argv[3:]
    for f in sorted(glob.glob(str(R / 'content/units/*.json'))):
        s = open(f, encoding='utf-8').read(); d = json.loads(s); hit = False
        for l in d.get('lessons', []):
            for c in l.get('meet') or []:
                if not isinstance(c, dict) or c.get('name') not in VOICES or (only and c['name'] not in only): continue
                v, sp, slug = VOICES[c['name']]; out = R / 'site/assets/audio/meet' / slug; out.mkdir(parents=True, exist_ok=True)
                lines = [('intro', c['intro'])] + [(str(i), x['a']) for i, x in enumerate(c['qa'])]
                for n, text in lines:
                    t = re.sub(r'\s+', ' ', text).strip()
                    a, rate = k.create(t, voice=v, speed=sp, lang='en-gb' if v[0] == 'b' else 'en-us')
                    wav = out / (n + '.wav'); sf.write(wav, a, rate)
                    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-codec:a', 'libmp3lame', '-b:a', '48k', out / (n + '.mp3')], check=True); wav.unlink()
                    print(slug, n, round(len(a) / rate, 1), 's')
                c.setdefault('voice', {}).update({'audio': slug, 'kokoro': v}); hit = True
        if hit:
            fmt = None
            for ind in (1, 2):
                for nl in ('', '\n'):
                    for ea in (False, True):
                        if json.dumps(json.loads(s), indent=ind, ensure_ascii=ea) + nl == s: fmt = (ind, nl, ea)
            assert fmt, f
            open(f, 'w', encoding='utf-8').write(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[2]) + fmt[1])
main()
