"""Q91: species 2 and 5 differ at the fewest places in the rows (ข)."""

PICTURE = {
    'close': 'nearest',
    'distant': 'farthest',
    'three': 'near',
    'six': 'middling',
}
# species: letters that differ from the first row, of 20
FACTS = {
    'nearest': 1,
    'near': 3,
    'middling': 6,
    'farthest': 9,
}
WANTED = {
    'close': lambda f: f == 1,
    'distant': lambda f: f == 9,
    'three': lambda f: f == 3,
    'six': lambda f: f == 6,
}


def solve(case='close', parts=('nearest', 'near', 'middling', 'farthest')):
    return parts.index(PICTURE[case]) + 1


def check(case='close', parts=('nearest', 'near', 'middling', 'farthest')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The pair whose rows differ least; the opening twenty letters are enough to tell."""
    rows = {1: "TACTGGTTTAAGTTTGTTAA", 2: "GGTCAACAAATCATAAAGAC", 4: "TACAGCTTTAAGTTTATTAA", 5: "GGTCAACAAATCATAAAGAT"}
    options = {"ก": (1, 2), "ข": (2, 5), "ค": (1, 5), "ง": (2, 4)}
    apart = {mark: sum(p != q for p, q in zip(rows[one], rows[other])) for mark, (one, other) in options.items()}
    return [min(apart, key=apart.get)]


PARAMS = {"case": 'close', "parts": ('nearest', 'near', 'middling', 'farthest')}
VARIANTS = [{"case": c, "parts": ('middling', 'nearest', 'farthest', 'near')} for c in PICTURE if c != 'close']
ANSWER = solve(**PARAMS)
