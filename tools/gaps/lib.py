"""Tiny helpers so each new lesson is written as plain data."""
_n = [0]
def Q(q, correct, wrongs, explain, pos=None):
    """Multiple choice. wrongs = [text] or [(text, hint)]. The right answer moves to a different slot each time."""
    _n[0] += 1
    pos = (_n[0] * 3 + 1) % (len(wrongs) + 1) if pos is None else pos
    ws = [(w, explain) if isinstance(w, str) else w for w in wrongs]
    choices = [w[0] for w in ws]; fb = [w[1] for w in ws]
    choices.insert(pos, correct); fb.insert(pos, '')
    return {'q': q, 'choices': choices, 'answer': pos, 'explain': explain, 'feedback': fb}

def lesson(slug, title, nav, seo, intro, desc, teaches, learn_heading, learn, vocab, ex, misc, guided, practice, quick, conn,
           explore, challenge, grownups, bp, missions, dig, wow=(), facts=(), builds=None, outcome_note=None):
    d = {'slug': slug, 'title': title, 'nav_title': nav, 'seo_title': seo, 'intro': intro, 'description': desc, 'teaches': teaches,
         'learn_heading': learn_heading, 'learn': [{'title': t, 'body': b} for t, b in learn],
         'vocab': [list(v) for v in vocab],
         'examples': [{'title': ex[0], 'steps': ex[1]}], 'misconception': {'claim': misc[0], 'why': misc[1]},
         'guided': {'problem': guided[0], 'steps': [{'q': q, 'answers': a, 'hint': h, 'explain': e} for q, a, h, e in guided[1]]},
         'practice': practice, 'quick_check': quick, 'connections': {'real_world': conn[0], 'think': conn[1]},
         'explore': {'heading': explore[0], 'text': explore[1], 'type': 'interactive', 'name': explore[2], 'query': explore[3],
                     'title': explore[4], 'height': explore[5], 'description': explore[6]},
         'challenge': {'title': challenge[0], 'text': challenge[1], 'steps': challenge[2]}, 'grownups': grownups,
         'big_picture': {'hook': bp[0], 'question': bp[1], 'outcome': bp[2], 'know': bp[3], 'fits': bp[4]},
         'builds': builds or teaches,
         'dig_deeper': [{'title': t, 'text': x} for t, x in dig],
         'missions': [{'kind': k, 'level': lv, 'title': t, 'text': x, 'steps': s} for k, lv, t, x, s in missions]}
    if wow: d['wow'] = [{'q': q, 'a': a} for q, a in wow]
    if facts: d['wow_facts'] = {'title': 'Wait, really?', 'items': [list(f) for f in facts]}
    return d
