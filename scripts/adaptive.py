"""Adaptive practice section for Math lessons (content/adaptive-practice.json lists the skills; the page script builds the card)."""
import json
from pathlib import Path

_CFG = json.loads((Path(__file__).resolve().parent.parent / 'content' / 'adaptive-practice.json').read_text())
SCRIPTS = ('adaptive-engine.js', 'adaptive-practice.js')
STYLES = ('adaptive-practice.css',)

def has(path):
    return path in _CFG['lessons']

def section(e, unit_id, path):
    """HTML for the lesson's adaptive-practice block, or '' if the lesson has none."""
    skills = _CFG['lessons'].get(path)
    if not skills:
        return ''
    theme = _CFG['themes'].get(unit_id, 'bakery')
    data = json.dumps({'skills': skills, 'theme': theme})
    return (f'<section id="adaptive" class="topic-section ap-section" data-adaptive><div class="section-kicker">Level up</div><h2>Practice that fits you</h2>'
            '<p>New questions every time. Get them right and they get harder. Need help? Use a hint or ask to see how it works, and the practice eases to where you are.</p>'
            f'<div class="ap" data-theme="{e(theme)}"><div class="ap-fallback">Loading your practice…</div></div>'
            f'<script type="application/json" class="ap-data">{data}</script>'
            '<noscript><p class="ap-fallback">The adaptive practice needs JavaScript. The questions above work without it.</p></noscript></section>')
