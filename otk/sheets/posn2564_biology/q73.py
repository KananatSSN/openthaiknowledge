"""Q73: cockles, mackerel and tamarind trees all lose most young early, type III (ค)."""

PICTURE = {
    'early': 'early',
    'late': 'late',
    'steady': 'steady',
    'stage': 'stage',
}
# curve: living of 1000 at a quarter, a half and three quarters of the longest life
FACTS = {
    'late': (960, 860, 560),
    'steady': (178, 32, 6),
    'early': (12, 6, 3),
    'stage': (900, 60, 45),
}
WANTED = {
    'early': lambda f: kind(f) == "III",
    'late': lambda f: kind(f) == "I",
    'steady': lambda f: kind(f) == "II",
    'stage': lambda f: kind(f) == "steps",
}


def solve(case='early', parts=('late', 'steady', 'early', 'stage')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='early', parts=('late', 'steady', 'early', 'stage')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def kind(curve):
    """Sort a curve by the share lost in each quarter of life."""
    early, middle, late = curve
    first, second = early / 1000, middle / early
    if first < 0.05:
        return "III"
    if first > 0.9 and second > 0.8:
        return "I"
    return "II" if abs(first - second) < 0.05 else "steps"


def paper():
    """The row whose three members all follow type III."""
    types = {"ก": ("II", "steps", "I"), "ข": ("III", "I", "I"), "ค": ("III", "III", "III"), "ง": ("II", "I", "III")}
    return [mark for mark, row in types.items() if set(row) == {kind(FACTS["early"])}]


PARAMS = {"case": 'early', "parts": ('late', 'steady', 'early', 'stage')}
VARIANTS = [{"case": c, "parts": ('early', 'late', 'stage', 'steady')} for c in PICTURE if c != 'early']
ANSWER = solve(**PARAMS)
