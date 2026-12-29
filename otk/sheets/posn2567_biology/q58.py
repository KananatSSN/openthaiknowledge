"""Q58: the tuber and an old leaf picked in the evening hold starch; a young tip in the morning does not: A and C (ค)."""

PICTURE = {
    'morning': 'young_tip',
    'evening': 'old_leaf',
    'store': 'tuber',
    'foil': 'half_covered',
}
# sample: share of it that iodine turns blue-black
FACTS = {
    'tuber': 1.0,
    'young_tip': 0.0,
    'old_leaf': 0.9,
    'half_covered': 0.45,
}
WANTED = {
    'morning': lambda f: f == 0,
    'evening': lambda f: 0.5 < f < 1,
    'store': lambda f: f == 1,
    'foil': lambda f: 0 < f < 0.5,
}


def solve(case='morning', parts=('tuber', 'young_tip', 'old_leaf', 'half_covered')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='morning', parts=('tuber', 'young_tip', 'old_leaf', 'half_covered')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option listing exactly the rows whose blue result is right."""
    blue = {"A": FACTS["tuber"] > 0.5, "B": FACTS["young_tip"] > 0.5, "C": FACTS["old_leaf"] > 0.5}
    options = {"ก": "AB", "ข": "BC", "ค": "AC", "ง": "ABC"}
    return [mark for mark, rows in options.items() if set(rows) == {row for row, right in blue.items() if right}]


PARAMS = {"case": 'morning', "parts": ('tuber', 'young_tip', 'old_leaf', 'half_covered')}
VARIANTS = [{"case": c, "parts": ('old_leaf', 'tuber', 'half_covered', 'young_tip')} for c in PICTURE if c != 'morning']
ANSWER = solve(**PARAMS)
