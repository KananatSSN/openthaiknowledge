"""Q96: sugar falls fastest from 20.00 to 22.00, when insulin works hardest (ข)."""

PICTURE = {
    'usual': 'usual',
    'diabetes': 'diabetes',
    'snack': 'snack',
    'no_supper': 'no_supper',
}
# person: blood sugar every two hours from 18.00 to 06.00
FACTS = {
    'usual': (100, 165, 123, 96, 98, 100, 100),
    'diabetes': (180, 290, 280, 262, 240, 220, 204),
    'snack': (100, 165, 123, 98, 160, 120, 100),
    'no_supper': (96, 94, 92, 90, 90, 88, 88),
}
WANTED = {
    'usual': lambda f: max(f) == f[1] and max(f) < 200 and steepest(f) == 1 and f[4] < 120 and max(f) > 120,
    'diabetes': lambda f: min(f) > 140,
    'snack': lambda f: f[4] > f[3] + 40,
    'no_supper': lambda f: max(f) < 110,
}


def solve(case='usual', parts=('usual', 'diabetes', 'snack', 'no_supper')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='usual', parts=('usual', 'diabetes', 'snack', 'no_supper')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def steepest(readings):
    """Which two-hour step falls the most."""
    falls = [a - b for a, b in zip(readings, readings[1:])]
    return falls.index(max(falls))


def paper():
    """Insulin works hardest where the student's sugar falls fastest."""
    steps = {"ก": 0, "ข": 1, "ค": 2, "ง": 5}
    return [mark for mark, step in steps.items() if step == steepest(FACTS["usual"])]


PARAMS = {"case": 'usual', "parts": ('usual', 'diabetes', 'snack', 'no_supper')}
VARIANTS = [{"case": c, "parts": ('snack', 'usual', 'no_supper', 'diabetes')} for c in PICTURE if c != 'usual']
ANSWER = solve(**PARAMS)
