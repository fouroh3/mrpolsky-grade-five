"""Wrap geometry interactive bodies: python3 tools/stories/geo_wrap.py (reads tools/stories/geo/*.body, writes templates/<name>.html)"""
import pathlib
H = pathlib.Path(__file__).parent
HEAD = '''<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>%(t)s</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Manrope:wght@700;800&display=swap">
<style>/*KIT_CSS*/
.app{grid-template-rows:auto minmax(0,1fr)}.pane{overflow-y:auto}
.q{font:700 16px/1.35 Manrope,sans-serif;margin:4px 0}
.ch{display:flex;gap:6px;flex-wrap:wrap}.ch button{min-height:42px;border-radius:10px;border:1.5px solid var(--line);background:var(--paper);color:var(--ink);font:700 15px "DM Sans";padding:2px 10px}.ch button.good{border-color:var(--teal);background:color-mix(in srgb,var(--teal) 16%%,var(--paper))}.ch button.bad{border-color:var(--red)}
.sel{font:inherit;min-height:40px;border-radius:10px;border:1.5px solid var(--line);background:var(--paper);color:var(--ink);padding:4px}
svg.fig{width:100%%;max-height:46vh;display:block;margin:4px auto}
%(css)s
</style></head><body><div class="app">
<div class="top"><h1>%(h)s</h1>%(tabs)s</div>
<div class="pane panel" id="pane"></div></div>
<script>/*KIT_KS*/</script>
<script>
(function(){var $=G5.$;
%(js)s
})();
</script></body></html>'''.replace('/*KIT_KS*/', '/*KIT_JS*/')
import sys
for f in sorted((H/'geo').glob('*.body')):
    t = f.read_text(); meta, js = t.split('\n---\n', 1)
    m = dict(l.split('=', 1) for l in meta.strip().split('\n'))
    css = m.get('css', '')
    tabs = ''
    if m.get('tabs'):
        tabs = '<div class="row">' + ''.join(f'<button class="btn" id="m{i+1}" aria-pressed="{"true" if i==0 else "false"}">{x}</button>' for i, x in enumerate(m['tabs'].split('|'))) + '</div>'
    (H/'templates'/(f.stem + '.html')).write_text(HEAD % dict(t=m['t'], h=m['h'], css=css, tabs=tabs, js=js))
    print(f.stem)
