"""Gives each hiStories interactive a look drawn from its own topic (like the NWMP "Commissioner's Orders" police file).
Injects a marked CSS block into site/interactives/<name>/index.html. Safe to re-run. Run: python3 tools/stories/theme_interactives.py"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2] / 'site/interactives'
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Special+Elite&family=Caveat:wght@600&display=swap">'

PAPER = '''
:root{--paper:#fbf6e8;--bg:#e9dfc4;--ink:#2a2118;--muted:#6b5a41;--line:#cdb98c;--soft:#f1e7c8;--blue:#7a1f1f;--gold:#8a5a12;--edge:#8a6d3b}
html.dark{--paper:#2a2418;--bg:#1b1710;--ink:#f1e6c8;--muted:#cdbb96;--line:#5a4b2e;--soft:#3a301c;--blue:#f0a8a0;--edge:#a58a58}
body{background:var(--bg) repeating-linear-gradient(0deg,rgba(120,90,40,.05) 0 2px,transparent 2px 5px)}
.panel{border-radius:4px;box-shadow:inset 0 0 0 4px var(--paper),inset 0 0 0 5px var(--line)}
.tabs button,.steps button,.btn{border-radius:4px}
'''
THEMES = {
'close-calls': PAPER + '''
:root{--blue:#1b1b1b}html.dark{--blue:#f1e6c8}
.top{display:block;text-align:center;border-top:4px double var(--ink);border-bottom:4px double var(--ink);padding:6px 4px 8px;margin:0 0 2px}
.top::before{content:"★ EXTRA ★  A TRUE STORY  ★ EXTRA ★";display:block;font:700 11px "Special Elite",monospace;letter-spacing:.3em;color:var(--muted)}
h1{font:900 clamp(24px,5vw,38px)/1 "Playfair Display",Georgia,serif;text-transform:uppercase;letter-spacing:.04em}
.hint{display:block;font:italic 13px Georgia,serif;margin-top:3px}
.tabs button{font-family:"Special Elite",monospace;font-weight:400}.tabs button[aria-selected=true]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.big{font:900 clamp(20px,3.4vw,28px)/1.1 "Playfair Display",Georgia,serif}
.pane p{font-family:Georgia,serif;font-size:16px}.tag{background:var(--ink);color:var(--paper);border-radius:2px;font-family:"Special Elite",monospace;letter-spacing:.08em}
.ch button{font-family:Georgia,serif;border-radius:4px}''',
'pig-war': PAPER + '''
:root{--paper:#f7efd9;--bg:#cfd9d6;--blue:#1c4f7a}html.dark{--bg:#102029}
body{background:var(--bg)}
.top{background:linear-gradient(#143a5c,#1c4f7a);color:#fff;border-radius:6px;padding:8px 12px;border-bottom:4px solid #b7791f}
.top::before{content:"⚓";font-size:26px;margin-right:8px}.top{justify-content:flex-start}.top h1{margin-right:auto}
h1{font:900 clamp(20px,3.4vw,28px)/1.05 "Playfair Display",Georgia,serif;color:#fff}.hint{color:#cfe0ee}
.steps button{font-family:"Special Elite",monospace;font-weight:400}.steps button[aria-selected=true]{background:#143a5c;border-color:#143a5c;color:#fff}
.big{font:900 22px/1.15 "Playfair Display",Georgia,serif}.pane .lab,.pane p{font-family:Georgia,serif}.big::before{content:"Ship’s log · ";font:400 12px "Special Elite",monospace;color:var(--muted);letter-spacing:.1em;text-transform:uppercase;display:block}
.meter{border:2px solid var(--ink);border-radius:4px;height:16px}.meter i{border-radius:0}''',
'war-lens': PAPER + '''
:root{--paper:#eceedd;--bg:#aeb394;--ink:#262b1a;--line:#8c9270;--soft:#dfe3c8;--blue:#3d4a1f}html.dark{--paper:#262a1a;--bg:#14170c;--ink:#e6e9d0}
.top{background:#3d4a1f;border-radius:4px;padding:8px 12px;border-bottom:4px solid #b3261e;gap:8px}
.top::before{content:"◉";color:#b3261e;font-size:20px}
h1{font:400 clamp(19px,3vw,26px)/1.1 "Special Elite",monospace;text-transform:uppercase;letter-spacing:.06em;color:#f3f4e4;margin-right:auto}
.tabs button{font-family:"Special Elite",monospace;font-weight:400;text-transform:uppercase;font-size:12px}.tabs button[aria-selected=true]{background:#3d4a1f;color:#fff;border-color:#3d4a1f}
.btn[aria-pressed=true]{background:#3d4a1f;color:#fff}
.big{font:400 20px/1.2 "Special Elite",monospace;text-transform:uppercase}.card{border:2px dashed var(--line);border-radius:4px;background:var(--paper)}''',
'remember-lab': '''
:root{--paper:#162036;--bg:#0b1220;--ink:#f1f4fa;--muted:#b8c2d6;--line:#33415e;--soft:#22304f;--blue:#ff6b63;--edge:#6a7894;color-scheme:dark}
body{background:radial-gradient(circle at 50% -20%,#243457,#0b1220 70%)}
.top{display:block;text-align:center;padding:8px 0 6px}
.top::before{content:"";display:block;width:34px;height:34px;margin:0 auto 4px;border-radius:50%;background:radial-gradient(circle at 50% 50%,#1a1a1a 0 15%,#d81f26 16% 100%);box-shadow:0 0 0 3px #fff2,0 0 20px #d81f2688}
h1{font:900 clamp(22px,4vw,32px)/1.05 "Playfair Display",Georgia,serif;letter-spacing:.04em;color:#fff}
.tabs button{background:#1d2a47;color:#e8edf8;border-color:#33415e;font-weight:700}.tabs button[aria-selected=true]{background:#d81f26;border-color:#d81f26;color:#fff}
.panel{border-color:#33415e;background:#162036}.big{font:900 22px/1.15 "Playfair Display",Georgia,serif;color:#fff}.pane p{font-family:Georgia,serif;font-size:16px}
.btn.pri{background:#d81f26;border-color:#d81f26;color:#fff}.ch button{background:#1d2a47;color:#f1f4fa;border-color:#33415e}.ch button.good{background:#14532d;border-color:#4ade80}.ch button.bad{border-color:#ff6b63}.card{background:#1d2a47;border-color:#33415e}''',
'homestead-lab': PAPER + '''
:root{--paper:#f6efd8;--bg:#d7c9a0;--blue:#2f5d32}html.dark{--bg:#1b1a10}
.top{display:block;text-align:center;background:var(--paper);border:3px double #2f5d32;border-radius:2px;padding:6px 8px 8px}
.top::before{content:"DOMINION LANDS OFFICE · NORTH-WEST TERRITORIES";display:block;font:400 10.5px "Special Elite",monospace;letter-spacing:.2em;color:#2f5d32}
h1{font:900 clamp(21px,3.6vw,30px)/1.1 "Playfair Display",Georgia,serif;color:var(--ink)}.hint{display:none}
.stats .st{border:2px solid #2f5d32;border-radius:3px;background:var(--paper)}.btn.pri{background:#2f5d32;border-color:#2f5d32;color:#fff}
.panel{background:repeating-linear-gradient(0deg,transparent 0 23px,rgba(47,93,50,.09) 23px 24px),var(--paper)}''',
'five-women': '''
:root{--blue:#5b21b6;--gold:#f5b301}
.top{background:linear-gradient(110deg,#4c1d95,#6d28d9);border-radius:8px;padding:8px 14px;border-bottom:5px solid #f5b301;position:relative;overflow:hidden}
.top::after{content:"VOTES FOR WOMEN";position:absolute;right:-18px;top:6px;transform:rotate(8deg);background:#f5b301;color:#2e1065;font:900 10px Manrope,sans-serif;letter-spacing:.15em;padding:3px 24px}
h1{font:900 clamp(21px,3.4vw,30px)/1.05 "Playfair Display",Georgia,serif;color:#fff}.hint{color:#e9d5ff}
.tabs button[aria-selected=true]{background:#5b21b6;color:#fff;border-color:#5b21b6}.btn.pri{background:#5b21b6;border-color:#5b21b6;color:#fff}
.panel{border-left:6px solid #f5b301}.big{font:900 22px/1.15 "Playfair Display",Georgia,serif}''',
}
THEMES['persons-case'] = THEMES['five-women']
START, END = '/*theme:start*/', '/*theme:end*/'
for name, css in THEMES.items():
    p = ROOT / name / 'index.html'
    s = p.read_text()
    s = re.sub(re.escape(START) + r'.*?' + re.escape(END), '', s, flags=re.S)
    if FONTS not in s: s = s.replace('</head>', FONTS + '</head>', 1)
    s = s.replace('</style>', START + css + END + '</style>', 1)
    assert START in s, name
    p.write_text(s)
    print('themed', name)
