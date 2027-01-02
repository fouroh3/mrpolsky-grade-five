"""Helper for authoring multiple-choice practice items.

Q(question, right, [(wrong, why), ...], explain) -> {q, choices, answer, explain, feedback}
The right answer goes to a position that rotates, so it is not always first.
feedback[i] is "" for the right choice and a short reason for each wrong one.
"""
_n = [0]
def Q(q, right, wrongs, explain):
    pos = _n[0] % (len(wrongs) + 1)
    _n[0] += 1
    choices = [w for w, _ in wrongs]
    feedback = [why for _, why in wrongs]
    choices.insert(pos, right)
    feedback.insert(pos, '')
    return {'q': q, 'choices': choices, 'answer': pos, 'explain': explain, 'feedback': feedback}
