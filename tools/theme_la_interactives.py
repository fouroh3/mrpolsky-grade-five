"""Give every Language Arts interactive a look that comes from its own topic (field notes, night sky, woodland, notebook,
film set, parchment, journal, newsroom, case file, courtroom, stage, dictionary). Idempotent: rewrites the block
between /*LA-THEME*/ and /*END-LA-THEME*/ just before </head>. Colours come from the shared variables, so dark mode keeps working."""
import os, re, urllib.parse
ROOT = os.path.join(os.path.dirname(__file__), '..', 'site', 'interactives')
def U(svg): return 'url("data:image/svg+xml,' + urllib.parse.quote(svg.replace('\n', ''), safe="/:= (),;-.") + '")'
def pines():
    t = ''.join(f'<path d="M{x} 240 l{-w} 0 l{w*.55} -{h*.45} l{-w*.4} 0 l{w*.5} -{h*.4} l{-w*.3} 0 l{w*.65} -{h*.5} l{w*.65} {h*.5} l{-w*.3} 0 l{w*.5} {h*.4} l{-w*.4} 0 l{w*.55} {h*.45} z" fill="rgba(21,64,38,.2)"/>' for x, w, h in [(40, 34, 150), (95, 44, 200), (160, 30, 120), (230, 50, 220), (300, 36, 160), (365, 46, 190)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="240" viewBox="0 0 420 240">{t}<path d="M0 240 H420" stroke="rgba(21,64,38,.28)" stroke-width="6"/></svg>'
def stars():
    import random; r = random.Random(7); s = ''
    for _ in range(34):
        c = r.choice(['rgba(79,70,229,.4)', 'rgba(245,158,11,.6)', 'rgba(124,58,237,.35)'])
        s += f'<circle cx="{r.randint(5,395)}" cy="{r.randint(5,255)}" r="{r.choice([1.5,2,2.5,3.5])}" fill="{c}"/>'
    s += '<path d="M60 40 a26 26 0 1 0 30 34 a20 20 0 1 1 -30 -34z" fill="rgba(245,158,11,.28)"/><circle cx="320" cy="90" r="26" fill="rgba(99,102,241,.22)"/><ellipse cx="320" cy="90" rx="46" ry="8" fill="none" stroke="rgba(245,158,11,.4)" stroke-width="3.5" transform="rotate(-18 320 90)"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="260" viewBox="0 0 400 260">{s}</svg>'
def wood():
    rings = ''.join(f'<circle cx="60" cy="210" r="{r}" fill="none" stroke="rgba(15,118,110,.2)" stroke-width="2"/>' for r in range(12, 120, 14))
    fern = ''.join(f'<path d="M{340+i*6} 260 q{20-i*6} -{50+i*10} {40} -{90+i*8}" fill="none" stroke="rgba(22,101,52,.28)" stroke-width="3" stroke-linecap="round"/>' for i in range(6))
    drops = ''.join(f'<path d="M{x} {y} q8 14 0 22 q-8 -8 0 -22z" fill="rgba(13,148,136,.28)"/>' for x, y in [(150, 120), (200, 170), (250, 90), (120, 200)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="260" viewBox="0 0 420 260">{rings}{fern}{drops}</svg>'
def film():
    s = ''.join(f'<rect x="{10+i*34}" y="4" width="18" height="12" rx="3" fill="rgba(124,58,237,.3)"/><rect x="{10+i*34}" y="224" width="18" height="12" rx="3" fill="rgba(124,58,237,.5)"/>' for i in range(12))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="240" viewBox="0 0 420 240">{s}</svg>'
def ink():
    return '<svg xmlns="http://www.w3.org/2000/svg" width="420" height="240" viewBox="0 0 420 240"><path d="M300 220 q40 -10 70 -80 q10 -20 20 -30 q-40 10 -60 50 q-20 40 -30 60z" fill="rgba(124,45,18,.2)"/><path d="M330 235 q20 -60 80 -120" stroke="rgba(124,45,18,.35)" stroke-width="3" fill="none"/><circle cx="40" cy="210" r="14" fill="rgba(124,45,18,.18)"/><circle cx="62" cy="228" r="6" fill="rgba(124,45,18,.18)"/></svg>'
def curtain():
    folds = ''.join(f'<path d="M{x} 0 Q{x+14} 300 {x} 600" stroke="rgba(190,18,60,.35)" stroke-width="3" fill="none"/>' for x in (24, 52, 80)) + ''.join(f'<path d="M{800-x} 0 Q{800-x-14} 300 {800-x} 600" stroke="rgba(190,18,60,.35)" stroke-width="3" fill="none"/>' for x in (24, 52, 80))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600" preserveAspectRatio="none"><path d="M0 0 H110 Q70 300 110 600 H0z" fill="rgba(190,18,60,.28)"/><path d="M800 0 H690 Q730 300 690 600 H800z" fill="rgba(190,18,60,.28)"/>{folds}<ellipse cx="400" cy="610" rx="300" ry="50" fill="rgba(251,191,36,.28)"/></svg>'
def court():
    cols = ''.join(f'<rect x="{30+i*80}" y="90" width="22" height="150" fill="rgba(30,58,138,.15)"/><rect x="{24+i*80}" y="84" width="34" height="10" fill="rgba(180,83,9,.3)"/><rect x="{24+i*80}" y="236" width="34" height="8" fill="rgba(180,83,9,.3)"/>' for i in range(5))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="250" viewBox="0 0 420 250">{cols}</svg>'

def orn(body, vb='0 0 240 70'):
    return U(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="240" height="70" fill="none" stroke="rgba(255,255,255,.24)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')
ORNS = {
 'field': orn('<path d="M20 50 l30 -10 l40 -4 l-8 -14 l14 0 l20 14 l30 -2 l12 6 l-12 4 l-30 2 l-20 14 l-12 0 l8 -14 l-40 4 z"/><path d="M170 60 l12 -30 l12 30 M182 60 v8 M200 60 l10 -22 l10 22"/>'),
 'space': orn('<circle cx="190" cy="34" r="14"/><ellipse cx="190" cy="34" rx="30" ry="6" transform="rotate(-18 190 34)"/><path d="M40 20 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z M110 48 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z"/>'),
 'wood': orn('<path d="M30 60 q10 -40 50 -44 q-2 36 -50 44z M30 60 l36 -34"/><path d="M150 14 q10 18 0 28 q-10 -10 0 -28z M190 30 q8 14 0 22 q-8 -8 0 -22z"/>'),
 'notebook': orn('<path d="M20 52 l60 -30 l8 8 l-60 30 l-12 4z M86 28 l6 6"/><text x="120" y="48" font-family="Georgia,serif" font-size="30" fill="rgba(255,255,255,.24)" stroke="none">A B C</text>'),
 'film': orn('<rect x="24" y="14" width="64" height="44" rx="4"/><path d="M24 26 h64 M40 14 l-8 12 M56 14 l-8 12 M72 14 l-8 12"/><path d="M130 22 l44 14 l-44 14z"/>'),
 'poem': orn('<path d="M24 56 q40 -50 90 -44 q-30 8 -50 40 q-10 4 -20 6z M24 56 l-6 8"/><path d="M140 40 h70 M140 52 h50 M140 28 h60"/>'),
 'journal': orn('<rect x="26" y="8" width="56" height="54" rx="4"/><path d="M60 8 v34 l-8 -8 -8 8 V8"/><path d="M110 24 h90 M110 36 h70 M110 48 h80"/>'),
 'news': orn('<text x="20" y="46" font-family="Georgia,serif" font-weight="700" font-size="26" fill="rgba(255,255,255,.22)" stroke="none">EXTRA!</text><path d="M150 18 h70 M150 30 h70 M150 42 h46"/>'),
 'case': orn('<circle cx="40" cy="30" r="18"/><path d="M53 43 l22 20"/><path d="M110 22 h80 M110 34 h60 M110 46 h72"/>'),
 'court': orn('<path d="M60 10 v50 M30 60 h60 M30 22 h60 M30 22 l-14 22 h28z M90 22 l-14 22 h28z"/><path d="M150 40 h60 M150 52 h40"/>'),
 'stage': orn('<path d="M30 56 q0 -34 24 -40 q24 6 24 40z"/><path d="M40 62 h28"/><path d="M130 14 l4 10 10 1 -8 7 3 10 -9 -6 -9 6 3 -10 -8 -7 10 -1z M180 30 l3 7 7 1 -6 5 2 7 -6 -4 -6 4 2 -7 -6 -5 7 -1z"/>'),
 'dict': orn('<text x="20" y="48" font-family="Georgia,serif" font-weight="700" font-size="34" fill="rgba(255,255,255,.24)" stroke="none">Aa</text><path d="M110 22 h100 M110 34 h80 M110 46 h90"/>'),
}
NOISE = 'radial-gradient(rgba(0,0,0,.05) 1px,transparent 1.2px) 0 0/6px 6px'

# Notebook family: the whole frame is one sheet of ruled paper. Lines and the red margin line live on .app,
# the margin line sits BEHIND the content in a left gutter, and nothing is drawn over the controls.
NB_EXTRA = (
 'html{background-image:none!important;background-color:var(--page)!important}'
 '.app{position:relative;isolation:isolate;padding:12px 16px 14px 56px!important;'
 'background:repeating-linear-gradient(0deg,transparent 0 27px,rgba(37,99,235,.13) 27px 28px) var(--page)}'
 '.app::before{content:"";position:absolute;z-index:-1;left:40px;top:0;bottom:0;width:2px;background:rgba(220,38,38,.38)}'
 '.dark .app{background:repeating-linear-gradient(0deg,transparent 0 27px,rgba(253,224,71,.09) 27px 28px) var(--page)}'
 '.dark .app::before{background:rgba(248,113,113,.4)}'
 '.top{border-radius:10px!important}'
 '.card,.box,.panel,.q,.stage{background:var(--card)!important}'
 '@media(max-width:560px){.app{padding:10px 10px 12px 40px!important}.app::before{left:28px}}')

FAMILIES = {
 'field': dict(font='"Iowan Old Style","Palatino Linotype",Georgia,serif', heading='ui-monospace,Menlo,Consolas,monospace', page='#f1e6cc', card='#fffaf0', ink='#2a2418', muted='#6b5d43', line='#d9c79c', soft='#f6ecd2', accent='#b4531f', band='linear-gradient(100deg,#1f4d2e,#2f6b3a)', band2='#d97706', scene=pines(), size='420px 240px', rep='repeat-x', pos='bottom',
   dark=dict(page='#101a14', card='#1b2a21', ink='#f3ead6', muted='#c2b79a', line='#3d5645', soft='#16241c', accent='#f59e42'), ornament='', extra='.card,.opt,.panel,.slot{border-radius:6px!important;box-shadow:4px 4px 0 rgba(42,36,24,.13)!important}'),
 'space': dict(font='"Trebuchet MS",Manrope,system-ui,sans-serif', heading='"Trebuchet MS",Manrope,sans-serif', page='#f2f1ff', card='#ffffff', ink='#1b1840', muted='#585487', line='#d7d4f5', soft='#ebe9fd', accent='#4f46e5', band='linear-gradient(100deg,#1e1b4b,#4338ca)', band2='#f59e0b', scene=stars(), size='400px 260px', rep='repeat', pos='top right',
   dark=dict(page='#0b1026', card='#151c3d', ink='#eef0ff', muted='#b3b8e6', line='#2c3670', soft='#111835', accent='#a5b4fc'), ornament='', extra='.card,.opt,.tab{border-radius:14px!important}.card,.opt{box-shadow:0 0 0 1px var(--line),0 6px 18px rgba(79,70,229,.16)!important}'),
 'wood': dict(font='Georgia,"Iowan Old Style",serif', heading='Georgia,"Iowan Old Style",serif', page='#f4ead2', card='#fffaf0', ink='#2b2a1f', muted='#665f45', line='#d8c9a2', soft='#f7efd9', accent='#0f766e', band='linear-gradient(100deg,#14532d,#0f766e)', band2='#d4a937', scene=wood(), size='420px 260px', rep='repeat-x', pos='bottom',
   dark=dict(page='#0f1b18', card='#17302a', ink='#f1ead2', muted='#bfc6ab', line='#2f5a4d', soft='#12241f', accent='#5eead4'), ornament='', extra='.card,.opt,.panel{border:3px double var(--line)!important;border-radius:4px!important}'),
 'notebook': dict(font='"Comic Neue","Trebuchet MS",Manrope,system-ui,sans-serif', heading='"Trebuchet MS",Manrope,sans-serif', page='#fffef6', card='#ffffff', ink='#14233f', muted='#51607a', line='#cfd9ee', soft='#f3f6fc', accent='#2563eb', band='linear-gradient(100deg,#24433a,#2f5d50)', band2='#f5d547', scene='', size='auto', rep='no-repeat', pos='top',
   extra=NB_EXTRA,
   dark=dict(page='#102019', card='#173028', ink='#eef6ee', muted='#b9cdbf', line='#2f5a4b', soft='#12261f', accent='#fde047'), ornament=''),
 'film': dict(font='Manrope,system-ui,sans-serif', heading='Manrope,system-ui,sans-serif', page='#f4f0f9', card='#ffffff', ink='#1d1535', muted='#5b5575', line='#ddd3ee', soft='#f1ecfa', accent='#7c3aed', band='linear-gradient(100deg,#0f0a1e,#2b1b4f)', band2='#f59e0b', scene=film(), size='420px 240px', rep='repeat-x', pos='bottom',
   dark=dict(page='#0d0a18', card='#17122b', ink='#f3effc', muted='#bdb5d6', line='#352b5c', soft='#120e22', accent='#c4b5fd'), ornament='', extra='.top{border-top:6px dashed rgba(255,255,255,.28)!important}'),
 'poem': dict(font='"Iowan Old Style","Palatino Linotype",Georgia,serif', heading='"Iowan Old Style",Georgia,serif', page='#f7efdc', card='#fffaee', ink='#33210f', muted='#7a6446', line='#e0cfa8', soft='#f8f0dc', accent='#9a3412', band='linear-gradient(100deg,#431407,#7c2d12)', band2='#e0b24c', scene=ink(), size='420px 240px', rep='no-repeat', pos='bottom right',
   dark=dict(page='#1a120a', card='#2a1d11', ink='#f6ebd6', muted='#cbb897', line='#5a4328', soft='#21170d', accent='#fdba74'), ornament='', extra='.top h1{font-style:italic}'),
 'journal': dict(font='"Iowan Old Style","Palatino Linotype",Georgia,serif', heading='"Iowan Old Style",Georgia,serif', page='#efe3cc', card='#fffaf0', ink='#2c1c0e', muted='#76603f', line='#dcc9a4', soft='#f6ecd5', accent='#92400e', band='repeating-linear-gradient(45deg,#4a2c14 0 3px,#523219 3px 6px)', band2='#d4a937', scene='', size='auto', rep='no-repeat', pos='top',
   extra='html{background-image:repeating-linear-gradient(0deg,transparent 0 27px,rgba(146,64,14,.12) 27px 28px)!important}',
   dark=dict(page='#17100a', card='#251a0f', ink='#f4e8d2', muted='#cdb893', line='#58402a', soft='#1d140b', accent='#fbbf77'), ornament=''),
 'news': dict(font='Georgia,"Times New Roman",serif', heading='Georgia,"Times New Roman",serif', page='#f0eee6', card='#fbfaf5', ink='#171717', muted='#5a5a52', line='#d4d1c4', soft='#f3f1e9', accent='#b91c1c', band='linear-gradient(100deg,#161616,#2b2b2b)', band2='#b91c1c', scene='', size='auto', rep='no-repeat', pos='top',
   extra='html{background-image:radial-gradient(rgba(0,0,0,.07) 1px,transparent 1.2px)!important;background-size:6px 6px!important}.top h1{font-variant:small-caps;letter-spacing:.04em}',
   dark=dict(page='#121212', card='#1c1c1c', ink='#efeee8', muted='#bdbbb0', line='#3a3a36', soft='#171717', accent='#f87171'), ornament=''),
 'case': dict(font='ui-monospace,"Courier New",Menlo,monospace', heading='ui-monospace,"Courier New",monospace', page='#e9d7a6', card='#f7ecc9', ink='#2b2112', muted='#6c5a36', line='#cdb77c', soft='#f1e4b8', accent='#991b1b', band='linear-gradient(100deg,#3b2a14,#5a4020)', band2='#b91c1c', scene='', size='auto', rep='no-repeat', pos='top',
   extra='.top h1{text-transform:uppercase;letter-spacing:.08em}.top::before{content:"CASE FILE";position:absolute;right:150px;top:6px;border:2px solid #fca5a5;color:#fca5a5;font:800 11px/1 ui-monospace,monospace;letter-spacing:.14em;padding:3px 6px;transform:rotate(4deg);opacity:.85}@media(max-width:560px){.top::before{display:none}}',
   dark=dict(page='#1d1709', card='#2a2110', ink='#f2e6c3', muted='#c9b98b', line='#5c4a24', soft='#231b0b', accent='#fca5a5'), ornament=''),
 'court': dict(font='Georgia,"Times New Roman",serif', heading='Georgia,"Times New Roman",serif', page='#eef1f8', card='#ffffff', ink='#101c3a', muted='#4d5a7a', line='#cfd7ea', soft='#f1f4fb', accent='#1e3a8a', band='linear-gradient(100deg,#0f1e45,#1e3a8a)', band2='#b45309', scene=court(), size='420px 250px', rep='repeat-x', pos='bottom',
   dark=dict(page='#0b1226', card='#131d3a', ink='#eaf0ff', muted='#b0bde3', line='#2b3b6e', soft='#0f1730', accent='#fbbf24'), ornament=''),
 'stage': dict(font='Manrope,system-ui,sans-serif', heading='Manrope,system-ui,sans-serif', page='#fbf1f3', card='#ffffff', ink='#2a0f19', muted='#7a4a58', line='#f0d0d8', soft='#fbeef1', accent='#be123c', band='linear-gradient(100deg,#4c0519,#9f1239)', band2='#f59e0b', scene=curtain(), size='100% 100%', rep='no-repeat', pos='center',
   dark=dict(page='#14070c', card='#241019', ink='#fdeef2', muted='#e1b4c1', line='#5a2437', soft='#1b0b12', accent='#fda4af'), ornament=''),
 'dict': dict(font='Georgia,"Iowan Old Style",serif', heading='Georgia,"Iowan Old Style",serif', page='#f6efdc', card='#fffcf3', ink='#1f2a28', muted='#5b6a66', line='#dcd2b3', soft='#f7f1de', accent='#0f766e', band='linear-gradient(100deg,#134e4a,#0f766e)', band2='#d4a937', scene='', size='auto', rep='no-repeat', pos='top',
   extra='.top h1{font-variant:small-caps;letter-spacing:.05em}.top h1::after{content:" · n.";font-style:italic;font-weight:400;opacity:.7}',
   dark=dict(page='#0f1a19', card='#17302d', ink='#eef4ef', muted='#b6c8c2', line='#2f5a54', soft='#122421', accent='#5eead4'), ornament=''),
}
def MAP():
    m = {}
    for n in 'hatchet-survival-map hatchet-chain hatchet-journey hatchet-refraction hatchet-survival-kit'.split(): m[n] = 'field'
    for n in 'wonder-choose-kind wonder-evidence wonder-feelings wonder-narrators wonder-precepts wonder-timeline wonder-web'.split(): m[n] = 'space'
    for n in 'tuck-character-web tuck-figurative-lab tuck-setting-detective tuck-theme-builder tuck-timeline tuck-turning-or-stuck tuck-wheel tuck-would-you-drink'.split(): m[n] = 'wood'
    for n in 'grammar-fix-it-factory grammar-fixer grammar-punctuation-shop grammar-sentence-sorter grammar-sentence-workshop grammar-spelling-lab grammar-tense-machine grammar-word-twins'.split(): m[n] = 'notebook'
    for n in 'plot-mountain story-spine lead-lab trait-detective cops-editor'.split(): m[n] = 'film'
    m.update({'poem-studio': 'poem', 'response-journal': 'journal', 'purpose-sorter': 'news', 'source-detective': 'case', 'argument-builder': 'court', 'voice-lab': 'stage', 'word-lab': 'dict'})
    return m
def css(f):
    L = lambda k: f[k]; D = f['dark']
    _k = [k for k, v in FAMILIES.items() if v is f][0]
    ORNURL = 'linear-gradient(#0000,#0000)' if _k == 'notebook' else ORNS[_k]
    scene = f"background-image:{U(f['scene'])};background-repeat:{f['rep']};background-position:{f['pos']};background-size:{f['size']};" if f['scene'] else ''
    return f"""/*LA-THEME*/
:root{{--page:{L('page')};--card:{L('card')};--ink:{L('ink')};--muted:{L('muted')};--line:{L('line')};--soft:{L('soft')};--accent:{L('accent')};--paper:{L('card')};--band:{L('band')};--band2:{L('band2')};--thfont:{L('font')};--thhead:{L('heading')}}}
html.dark,.dark{{--page:{D['page']};--card:{D['card']};--ink:{D['ink']};--muted:{D['muted']};--line:{D['line']};--soft:{D['soft']};--accent:{D['accent']};--paper:{D['card']}}}
html{{background-color:var(--page)!important;{scene}background-attachment:fixed}}
body{{background:transparent!important;font-family:var(--thfont)!important}}
h1,h2,h3,.kick{{font-family:var(--thhead)}}
.top{{background:{ORNURL} right 34% center/auto 70% no-repeat,var(--band)!important;color:#fff!important;border-radius:12px;padding:10px 14px!important;border-bottom:4px solid var(--band2)!important;position:relative;overflow:hidden;box-shadow:0 2px 10px rgba(0,0,0,.18)}}
.top h1,.top .sub,.top .kick,.top span.t,.top .t{{color:#fff!important}}.top .kick{{color:var(--band2)!important;letter-spacing:.1em;text-transform:uppercase}}
.top .ghost,.top .btn:not(.primary){{background:rgba(255,255,255,.14)!important;color:#fff!important;border-color:rgba(255,255,255,.4)!important}}
.top .pill{{background:rgba(255,255,255,.92)!important;color:#1b1b1b!important;border-color:transparent!important}}
.card,.box,.panel,.stage,.paper,.q{{border-color:var(--line)!important;box-shadow:0 2px 8px rgba(0,0,0,.08)}}
.top h1 span{{color:var(--band2)!important}}
.btn.primary,button.primary{{background:var(--accent)!important;border-color:var(--accent)!important}}
.tab[aria-selected=true],.tabs button[aria-selected=true],.tabs button[aria-pressed=true],.mode button[aria-pressed=true]{{background:var(--accent)!important;border-color:var(--accent)!important}}
{f.get('extra','')}
/*END-LA-THEME*/"""
def apply(name, fam):
    p = os.path.join(ROOT, name, 'index.html'); s = open(p, encoding='utf-8').read()
    s = re.sub(r'/\*LA-THEME\*/.*?/\*END-LA-THEME\*/', '', s, flags=re.S)
    s = s.replace('</style>\n</head>', '</style>\n</head>')
    block = css(FAMILIES[fam])
    i = s.rfind('</style>', 0, s.find('</head>'))
    s = s[:i] + block + '\n' + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
if __name__ == '__main__':
    m = MAP()
    import sys
    only = sys.argv[1:]
    m = {n: f for n, f in m.items() if not only or f in only}
    for n, fam in m.items(): apply(n, fam)
    print('themed', len(m), 'interactives')
