#!/usr/bin/env python3
"""Inject a topic-themed style layer into every Science lab (idempotent).

Each lab gets <style id="g5-theme"> just before </head>: palette variables
(light + dark), a themed background, card/button styling, headings in a theme
font and a small stamped plate on the stage. Nothing here touches layout size.
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2] / "site/interactives"

GRID = "linear-gradient(rgba(%s) 1px,transparent 1px),linear-gradient(90deg,rgba(%s) 1px,transparent 1px)"

def grid(c, s=22):
    return f"background-image:{GRID % (c, c)};background-size:{s}px {s}px"

# name: light vars, dark vars, bg css, card css, font, plate label, button radius
THEMES = {
 "field": dict(
  light="--bg:#e9f0dc;--panel:#fcfaf0;--ink:#1d3320;--muted:#4a5f45;--line:#aabf93;--accent:#2f7d3b;--accent-soft:#dcebcb;--chip:#eef3e2",
  dark="--bg:#0f1a10;--panel:#172616;--ink:#e6f1dc;--muted:#a9bf9d;--line:#2f4a2c;--accent:#7fd18a;--accent-soft:#21381f;--chip:#1d2f1b",
  bg=grid("47,125,59,.07", 26),
  card="border-radius:10px 22px 10px 22px;box-shadow:inset 0 3px 0 var(--accent),0 1px 0 rgba(0,0,0,.04)",
  font='Georgia,"Times New Roman",serif', plate="FIELD NOTEBOOK", pc="#2f7d3b", pt="#fff"),
 "atlas": dict(
  light="--bg:#ecdfc2;--panel:#f8f0dc;--ink:#3a2812;--muted:#6a5436;--line:#c8b383;--accent:#a8442b;--accent-soft:#f0dcc0;--chip:#f1e5c8",
  dark="--bg:#1b150c;--panel:#2a2013;--ink:#f3e6c9;--muted:#c9b48b;--line:#4f3f24;--accent:#e58a63;--accent-soft:#3a2a17;--chip:#33271a",
  bg="background-image:radial-gradient(rgba(120,80,30,.08) 1px,transparent 1.5px);background-size:14px 14px",
  card="border-radius:4px;border:1px solid var(--line);box-shadow:inset 0 0 0 3px var(--panel),inset 0 0 0 4px var(--line)",
  font='Georgia,"Times New Roman",serif', plate="ATLAS PLATE", pc="#a8442b", pt="#fff7e6"),
 "weather": dict(
  light="--bg:#dfe9f2;--panel:#f6f9fc;--ink:#12283d;--muted:#486178;--line:#9db4c9;--accent:#1d6fb8;--accent-soft:#d7e8f7;--chip:#e8f0f8",
  dark="--bg:#0c1520;--panel:#14212f;--ink:#e6eef7;--muted:#a3b6ca;--line:#27415a;--accent:#6fb4f2;--accent-soft:#183552;--chip:#1a2a3b",
  bg="background-image:repeating-linear-gradient(0deg,rgba(29,111,184,.05) 0 2px,transparent 2px 26px)",
  card="border-radius:8px;box-shadow:inset 0 4px 0 #1d6fb8,inset 0 5px 0 #f2b632",
  font='"Trebuchet MS",system-ui,sans-serif', plate="FORECAST DESK", pc="#12283d", pt="#f2b632"),
 "control": dict(
  light="--bg:#1d2331;--panel:#272f43;--ink:#f1f3f8;--muted:#b4bdd0;--line:#46506b;--accent:#ffb020;--accent-soft:#3a3623;--chip:#323b52;--good:#4ade80;--bad:#fb7185",
  dark="--bg:#12161f;--panel:#1c2232;--ink:#f1f3f8;--muted:#a9b3c7;--line:#38415a;--accent:#ffb020;--accent-soft:#33301f;--chip:#262d42;--good:#4ade80;--bad:#fb7185",
  bg=grid("255,176,32,.06", 24),
  card="border-radius:6px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.05),inset 0 3px 0 #ffb020;background-image:linear-gradient(180deg,rgba(255,255,255,.04),transparent 40%)",
  font='ui-monospace,"SF Mono",Menlo,Consolas,monospace', plate="CONTROL PANEL", pc="#ffb020", pt="#1d2331", dk=True),
 "clipboard": dict(
  light="--bg:#d9dde3;--panel:#fffffb;--ink:#1c2430;--muted:#515d6d;--line:#b6c4d6;--accent:#c0392b;--accent-soft:#fbe4df;--chip:#eef2f7",
  dark="--bg:#14171c;--panel:#1f242c;--ink:#eceff4;--muted:#aab4c2;--line:#38414e;--accent:#ff8a78;--accent-soft:#3a2420;--chip:#2a303a",
  bg=grid("90,120,170,.10", 20),
  card="border-radius:3px;border-left:5px solid var(--accent);box-shadow:0 2px 0 rgba(0,0,0,.08);background-image:repeating-linear-gradient(0deg,transparent 0 23px,rgba(90,120,170,.12) 23px 24px)",
  font='"Courier New",ui-monospace,monospace', plate="LAB REPORT", pc="#c0392b", pt="#fff"),
 "body": dict(
  light="--bg:#f3e6e0;--panel:#fffaf6;--ink:#3a1c22;--muted:#74504f;--line:#dcbdb6;--accent:#b3263e;--accent-soft:#f8dfe0;--chip:#f8ece7",
  dark="--bg:#1a0e11;--panel:#27161a;--ink:#f6e6e4;--muted:#cfaaa6;--line:#4d2b31;--accent:#ff8097;--accent-soft:#3d1c24;--chip:#321c21",
  bg="background-image:radial-gradient(rgba(179,38,62,.07) 1.5px,transparent 2px);background-size:18px 18px",
  card="border-radius:16px;box-shadow:inset 0 3px 0 var(--accent),0 2px 8px rgba(179,38,62,.08)",
  font='Georgia,"Times New Roman",serif', plate="ANATOMY CHART", pc="#b3263e", pt="#fff"),
 "observatory": dict(
  light="--bg:#0a1130;--panel:#131c44;--ink:#eaf0ff;--muted:#aebbe0;--line:#2d3b75;--accent:#ffd36b;--accent-soft:#2a2f5e;--chip:#1b2658;--good:#6ee7a0;--bad:#ff8a8a",
  dark="--bg:#060a1f;--panel:#0e1538;--ink:#eaf0ff;--muted:#a3b0d8;--line:#27346a;--accent:#ffd36b;--accent-soft:#232853;--chip:#161f4d;--good:#6ee7a0;--bad:#ff8a8a",
  bg="background-image:radial-gradient(1.5px 1.5px at 20px 30px,#fff,transparent),radial-gradient(1px 1px at 90px 80px,#cfe0ff,transparent),radial-gradient(1.5px 1.5px at 150px 20px,#ffe9a8,transparent),radial-gradient(1px 1px at 60px 140px,#fff,transparent);background-size:180px 180px",
  card="border-radius:12px;box-shadow:inset 0 0 0 1px rgba(255,211,107,.18),0 0 18px rgba(80,110,255,.12)",
  font='Georgia,"Times New Roman",serif', plate="STAR LOG", pc="#ffd36b", pt="#0a1130", dk=True),
 "bench": dict(
  light="--bg:#dcecec;--panel:#f9fdfc;--ink:#10302f;--muted:#44686a;--line:#9fc4c3;--accent:#0e8f8a;--accent-soft:#d2eeec;--chip:#e6f4f3",
  dark="--bg:#0a1818;--panel:#122626;--ink:#e0f4f2;--muted:#9fc6c3;--line:#244847;--accent:#4fd6cf;--accent-soft:#16403f;--chip:#183433",
  bg=grid("14,143,138,.09", 32),
  card="border-radius:10px;box-shadow:inset 0 3px 0 var(--accent),0 0 0 3px rgba(14,143,138,.07)",
  font='"Trebuchet MS",system-ui,sans-serif', plate="LAB BENCH", pc="#0e8f8a", pt="#fff"),
 "flight": dict(
  light="--bg:#d6e9f6;--panel:#fbfdff;--ink:#14293d;--muted:#4a6379;--line:#a7c4da;--accent:#e4572e;--accent-soft:#fde3d9;--chip:#e9f2f9",
  dark="--bg:#0b1623;--panel:#13243a;--ink:#e8f0f9;--muted:#a5b9ce;--line:#27425f;--accent:#ff8a63;--accent-soft:#3b2318;--chip:#1a2d45",
  bg="background-image:repeating-linear-gradient(135deg,rgba(228,87,46,.07) 0 10px,transparent 10px 20px)",
  card="border-radius:8px;border-top:6px solid var(--accent);box-shadow:0 2px 0 rgba(0,0,0,.06)",
  font='"Trebuchet MS",system-ui,sans-serif', plate="FLIGHT LOG", pc="#e4572e", pt="#fff"),
 "blueprint": dict(
  light="--bg:#0f3a66;--panel:#14477a;--ink:#eaf4ff;--muted:#b6d2f0;--line:#5f93c7;--accent:#ffd23f;--accent-soft:#1d5a96;--chip:#1b5389;--good:#6ee7a0;--bad:#ff9a9a",
  dark="--bg:#082644;--panel:#0d3560;--ink:#eaf4ff;--muted:#a9c8ea;--line:#3f7ab5;--accent:#ffd23f;--accent-soft:#134a80;--chip:#124273;--good:#6ee7a0;--bad:#ff9a9a",
  bg=grid("255,255,255,.07", 22),
  card="border-radius:2px;border:1px dashed var(--line);box-shadow:inset 0 0 0 3px var(--panel),inset 0 0 0 4px rgba(255,255,255,.18)",
  font='ui-monospace,"SF Mono",Menlo,Consolas,monospace', plate="BLUEPRINT", pc="#ffd23f", pt="#0f3a66", dk=True),
 "console": dict(
  light="--bg:#08140e;--panel:#0f2218;--ink:#d8ffe6;--muted:#8fc9a4;--line:#1f4d34;--accent:#39ff88;--accent-soft:#12331f;--chip:#143022;--good:#39ff88;--bad:#ff7b7b",
  dark="--bg:#050d09;--panel:#0b1a12;--ink:#d8ffe6;--muted:#86c29b;--line:#1a4129;--accent:#39ff88;--accent-soft:#0f2a1a;--chip:#102619;--good:#39ff88;--bad:#ff7b7b",
  bg="background-image:repeating-linear-gradient(0deg,rgba(57,255,136,.04) 0 1px,transparent 1px 4px)",
  card="border-radius:4px;box-shadow:inset 0 0 0 1px rgba(57,255,136,.12),0 0 14px rgba(57,255,136,.06)",
  font='ui-monospace,"SF Mono",Menlo,Consolas,monospace', plate="CODE CONSOLE", pc="#39ff88", pt="#08140e", dk=True),
}

LABS = {
 "field": "wetland-lab wetland-web-lab adaptation-lab plant-parts-lab photosynthesis-lab",
 "atlas": "seasons-lab day-night-lab climate-lab energy-mix-lab",
 "weather": "weather-station-lab cloud-lab fronts-lab water-cycle-lab",
 "control": "circuit-lab static-lab magnet-lab energy-saver-lab energy-transform-lab",
 "clipboard": "fair-test-lab hypothesis-builder graph-lab measure-lab",
 "body": "body-systems-lab heart-lungs-lab digestion-lab bones-muscles-lab",
 "observatory": "moon-phases-lab eclipse-lab sky-lab",
 "bench": "particle-lab density-lab mixture-lab squeeze-lab diffusion-lab",
 "flight": "flight-forces parachute-lab wing-lab launch-lab",
 "blueprint": "boat-lab design-cycle",
 "console": "code-blocks",
}
PLATES = {  # per-lab plate text override
 "wetland-lab": "WETLAND FIELD NOTES", "wetland-web-lab": "FOOD WEB CHART", "adaptation-lab": "ADAPTATION FILE",
 "plant-parts-lab": "BOTANY SKETCHBOOK", "photosynthesis-lab": "LEAF LAB NOTES",
 "seasons-lab": "ORRERY PLATE", "day-night-lab": "GLOBE PLATE", "climate-lab": "CLIMATE ATLAS", "energy-mix-lab": "ENERGY ATLAS",
 "weather-station-lab": "WEATHER STATION", "cloud-lab": "CLOUD SPOTTER", "fronts-lab": "SYNOPTIC MAP", "water-cycle-lab": "WATER CYCLE DESK",
 "circuit-lab": "CIRCUIT BOARD", "static-lab": "STATIC LAB", "magnet-lab": "MAGNET BENCH", "energy-saver-lab": "ENERGY METER", "energy-transform-lab": "ENERGY CONSOLE",
 "fair-test-lab": "FAIR TEST REPORT", "hypothesis-builder": "HYPOTHESIS FORM", "graph-lab": "DATA SHEET", "measure-lab": "MEASURE LOG",
 "body-systems-lab": "BODY SYSTEMS CHART", "heart-lungs-lab": "HEART & LUNGS CHART", "digestion-lab": "DIGESTION CHART", "bones-muscles-lab": "SKELETON CHART",
 "moon-phases-lab": "MOON LOG", "eclipse-lab": "ECLIPSE LOG", "sky-lab": "SKY LOG",
 "particle-lab": "PARTICLE BENCH", "density-lab": "DENSITY BENCH", "mixture-lab": "MIXTURE BENCH", "squeeze-lab": "PRESSURE BENCH", "diffusion-lab": "DIFFUSION BENCH",
 "flight-forces": "FLIGHT LOG", "parachute-lab": "DROP LOG", "wing-lab": "WING TEST LOG", "launch-lab": "LAUNCH LOG",
 "boat-lab": "SHIP PLANS", "design-cycle": "DESIGN BRIEF", "code-blocks": "CODE CONSOLE",
}

REWRITTEN = set("fair-test-lab graph-lab hypothesis-builder static-lab design-cycle code-blocks".split())
BOTTOM = set("bones-muscles-lab energy-saver-lab moon-phases-lab".split())

def css(lab, key):
    t = THEMES[key]
    plate = PLATES.get(lab, t["plate"])
    dark_block = f"html.dark{{{t['dark']}}}"
    extra = ""
    if lab in REWRITTEN:
        alias = "--paper:var(--panel);--soft:var(--accent-soft)"
        dark_block = f"html.dark{{{t['dark']};{alias}}}"
        extra = (f":root{{{alias}}}\n.top,html.dark .top{{background:{t['pc']};color:{t['pt']};font-family:{t['font']}}}"
                 ".top *{color:inherit}\n")
    pos = "top:auto;bottom:8px" if lab in BOTTOM else "top:8px"
    if lab == "parachute-lab":
        pos = "top:8px;right:auto;left:50%;margin-left:-40px"
    return f"""<style id="g5-theme">
/* topic theme: {key} */
:root{{{t['light']}}}
{dark_block}
{extra}html,body{{background-color:var(--bg);{t['bg']}}}
.card,.side>.card,.panel{{{t['card']}}}
.card.stage,.stage{{box-shadow:0 0 0 3px var(--panel),0 0 0 4px var(--line)}}
h1,h2,h3,.lbl,.status{{font-family:{t['font']}}}
.stage{{position:relative}}
.stage::after{{content:"{plate}";position:absolute;{'' if lab=='parachute-lab' else 'right:8px;'}{pos};z-index:3;pointer-events:none;font:700 11px/1 {t['font']};letter-spacing:.09em;padding:4px 7px;border-radius:3px;background:{t['pc']};color:{t['pt']};opacity:.92;transform:rotate(1.5deg);box-shadow:0 1px 3px rgba(0,0,0,.3)}}
@media(max-width:620px){{.stage::after{{top:auto;bottom:6px;right:6px}}}}
</style>
"""

def main():
    n = 0
    for key, labs in LABS.items():
        for lab in labs.split():
            p = ROOT / lab / "index.html"
            s = p.read_text()
            s = re.sub(r'<style id="g5-theme">.*?</style>\n', "", s, flags=re.S)
            s = s.replace("</head>", css(lab, key) + "</head>", 1)
            p.write_text(s); n += 1
    print("themed", n)

if __name__ == "__main__":
    main()
