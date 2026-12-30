"""Q74: exponential growth goes on without a limit (ข)."""

PICTURE = {
    'doubling': 'doubling',
    'levelling': 'levelling',
    'steady': 'steady',
    'crash': 'crash',
}
# herd: heads counted at six equal steps of time
FACTS = {
    'doubling': (2, 4, 8, 16, 32, 64),
    'steady': (4, 16, 28, 40, 52, 64),
    'levelling': (3, 9, 24, 42, 49, 50),
    'crash': (4, 12, 36, 60, 14, 6),
}
WANTED = {
    'doubling': lambda f: len({b / a for a, b in zip(f, f[1:])}) == 1,
    'levelling': lambda f: f == tuple(sorted(f)) and f[-1] - f[-2] < 3,
    'steady': lambda f: len({b - a for a, b in zip(f, f[1:])}) == 1,
    'crash': lambda f: f[-1] < max(f) / 2,
}


def solve(case='doubling', parts=('doubling', 'steady', 'levelling', 'crash')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='doubling', parts=('doubling', 'steady', 'levelling', 'crash')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims on the doubling herd."""
    herd = FACTS["doubling"]
    gains = [b - a for a, b in zip(herd, herd[1:])]
    claims = {"ก": len(set(gains)) == 1,                    # heads gained each step are not constant
              "ข": gains == sorted(gains) and gains[-1] > gains[0], "ค": len(set(gains)) == 1, "ง": False}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'doubling', "parts": ('doubling', 'steady', 'levelling', 'crash')}
VARIANTS = [{"case": c, "parts": ('levelling', 'doubling', 'crash', 'steady')} for c in PICTURE if c != 'doubling']
ANSWER = solve(**PARAMS)
