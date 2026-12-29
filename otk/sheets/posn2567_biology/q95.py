"""Q95: low thyroxine with high TSH means the thyroid itself is failing: hypothyroidism (ก)."""

PICTURE = {
    'weak': 'thyroid_weak',
    'calling': 'pituitary_weak',
    'over': 'thyroid_wild',
    'driven': 'pituitary_wild',
}
# patient: blood levels against a normal of 100: (thyroxine, TSH)
FACTS = {
    'thyroid_weak': (30, 230),
    'pituitary_weak': (35, 25),
    'thyroid_wild': (220, 15),
    'pituitary_wild': (210, 240),
}
WANTED = {
    'weak': lambda f: f[0] < 100 < f[1],
    'calling': lambda f: f[0] < 100 and f[1] < 100,
    'over': lambda f: f[1] < 100 < f[0],
    'driven': lambda f: f[0] > 100 and f[1] > 100,
}


def solve(case='weak', parts=('thyroid_weak', 'pituitary_weak', 'thyroid_wild', 'pituitary_wild')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='weak', parts=('thyroid_weak', 'pituitary_weak', 'thyroid_wild', 'pituitary_wild')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'weak', "parts": ('thyroid_weak', 'pituitary_weak', 'thyroid_wild', 'pituitary_wild')}
VARIANTS = [{"case": c, "parts": ('thyroid_wild', 'thyroid_weak', 'pituitary_wild', 'pituitary_weak')} for c in PICTURE if c != 'weak']
ANSWER = solve(**PARAMS)
