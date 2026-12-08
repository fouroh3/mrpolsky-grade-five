import sys, pathlib, importlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
ROOT = pathlib.Path(__file__).resolve().parents[2]
UNIT = {}
def write(mods):
    allS = {}
    for m in mods:
        allS.update(importlib.import_module(m).S)
    return allS
def sheet(S, names, path='/tmp/math-sheet.html', out=None):
    html = '<body style="background:#222;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:6px;padding:6px">' + ''.join(f'<div><img style="width:100%;display:block" src="data:image/svg+xml;base64,{__import__("base64").b64encode(S[n].encode()).decode()}"><small style="color:#fff">{n}</small></div>' for n in names) + '</body>'
    pathlib.Path(path).write_text(html)
if __name__ == '__main__':
    import scenes_a
    names = list(scenes_a.S)
    for i in range(0, len(names), 12):
        sheet(scenes_a.S, names[i:i+12], f'/tmp/sheet_a{i//12}.html')
    print(len(names))
