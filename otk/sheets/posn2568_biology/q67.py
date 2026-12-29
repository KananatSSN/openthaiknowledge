"""Q67: without water the kidney filters a little less, takes back nearly all water and makes little, concentrated urine (ง)."""

PICTURE = {
    'dry': 'desert',
    'full': 'drank_much',
    'deaf': 'no_answer',
    'normal': 'usual',
}
# state: (ADH, water channels open, urine)
FACTS = {
    'usual': (4, 3, 5),
    'desert': (8, 6, 2),
    'drank_much': (0, 0, 9),
    'no_answer': (8, 0, 9),
}
WANTED = {
    'dry': lambda f: f[2] == 2,
    'full': lambda f: f[0] == 0,
    'deaf': lambda f: f[0] == 8 and f[1] == 0,
    'normal': lambda f: f[0] == 4,
}


def solve(case='dry', parts=('usual', 'desert', 'drank_much', 'no_answer')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='dry', parts=('usual', 'desert', 'drank_much', 'no_answer')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'dry', "parts": ('usual', 'desert', 'drank_much', 'no_answer')}
VARIANTS = [{"case": c, "parts": ('drank_much', 'usual', 'no_answer', 'desert')} for c in PICTURE if c != 'dry']
ANSWER = solve(**PARAMS)
