"""Q52: one flower with one pistil gives a simple fruit; 15 ovules give up to 15 seeds (ก)."""

PICTURE = {
    'two': 'two',
    'one': 'one',
    'three': 'three',
    'five': 'five',
}
# ovary: (carpels, ovules seen in the slice)
FACTS = {
    'one': (1, 2),
    'two': (2, 8),
    'three': (3, 6),
    'five': (5, 10),
}
WANTED = {
    'two': lambda f: f[0] == 2,
    'one': lambda f: f[0] == 1,
    'three': lambda f: f[0] == 3,
    'five': lambda f: f[1] == 10,
}


def solve(case='two', parts=('one', 'two', 'three', 'five')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='two', parts=('one', 'two', 'three', 'five')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """One flower, one pistil of two joined carpels, fifteen ovules."""
    flowers, pistils, ovules = 1, 1, 15
    kind = "simple" if flowers == 1 and pistils == 1 else "aggregate"
    rows = {"ก": ("simple", 15), "ข": ("aggregate", 15), "ค": ("simple", 10), "ง": ("aggregate", 10)}
    return [mark for mark, row in rows.items() if row == (kind, ovules)]


PARAMS = {"case": 'two', "parts": ('one', 'two', 'three', 'five')}
VARIANTS = [{"case": c, "parts": ('three', 'one', 'five', 'two')} for c in PICTURE if c != 'two']
ANSWER = solve(**PARAMS)
