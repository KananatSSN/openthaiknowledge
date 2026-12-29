"""Q78: 20 holes in 40 square metres, half a rabbit to a hole, 0.25 rabbits a square metre (ก)."""

PICTURE = {
    'quarter': 'sparse',
    'half': 'middling',
    'three': 'busy',
    'one': 'crowded',
}
# meadow: holes in each of four squares of 2 m by 2 m
FACTS = {
    'sparse': (3, 1, 2, 2),
    'middling': (5, 3, 4, 4),
    'busy': (6, 7, 5, 6),
    'crowded': (8, 9, 7, 8),
}
WANTED = {
    'quarter': lambda f: sum(f) / 16 * 2 / 4 == 0.25,
    'half': lambda f: sum(f) / 16 * 2 / 4 == 0.5,
    'three': lambda f: sum(f) / 16 * 2 / 4 == 0.75,
    'one': lambda f: sum(f) / 16 * 2 / 4 == 1,
}


def solve(case='quarter', parts=('sparse', 'middling', 'busy', 'crowded')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='quarter', parts=('sparse', 'middling', 'busy', 'crowded')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option equal to rabbits in a square metre."""
    holes = (3, 3, 0, 2, 2, 1, 0, 4, 1, 4)
    density = sum(holes) / (len(holes) * 4) * 2 / 4
    return [mark for mark, value in {"ก": 0.25, "ข": 0.3, "ค": 0.5, "ง": 1.0}.items() if abs(density - value) < 1e-9]


PARAMS = {"case": 'quarter', "parts": ('sparse', 'middling', 'busy', 'crowded')}
VARIANTS = [{"case": c, "parts": ('busy', 'sparse', 'crowded', 'middling')} for c in PICTURE if c != 'quarter']
ANSWER = solve(**PARAMS)
