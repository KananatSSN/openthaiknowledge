"""Q70: a man with only 2C cells has no cells in meiosis at all, so a fault in parting homologous pairs is the wrong reading (ง)."""

PICTURE = {
    'stopped': 'no_halving',
    'empty': 'body_only',
    'healthy': 'normal',
    'partly': 'blocked_duct',
}
# sample: heights of the peaks at C, 2C and 4C
FACTS = {
    'normal': (9, 2, 1.2),
    'blocked_duct': (7, 6, 3),
    'no_halving': (0, 8, 4.5),
    'body_only': (0, 9, 0),
}
WANTED = {
    'stopped': lambda f: f[0] == 0 and f[2] > 0,
    'empty': lambda f: f[0] == 0 and f[2] == 0,
    'healthy': lambda f: f[0] > 3 * f[1],
    'partly': lambda f: 0 < f[0] < 2 * f[1],
}


def solve(case='stopped', parts=('normal', 'blocked_duct', 'no_halving', 'body_only')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='stopped', parts=('normal', 'blocked_duct', 'no_halving', 'body_only')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim fails: each man is read off as the peaks he shows at C, 2C and 4C."""
    peaks = {"A": {1, 2, 4}, "B": {2, 4}, "C": {2}}
    claims = {"ก": 1 in peaks["A"], "ข": 1 not in peaks["B"], "ค": {1, 2, 4} == peaks["A"],
              "ง": 4 in peaks["C"]}                         # a halving fault would leave 4C cells
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'stopped', "parts": ('normal', 'blocked_duct', 'no_halving', 'body_only')}
VARIANTS = [{"case": c, "parts": ('no_halving', 'normal', 'body_only', 'blocked_duct')} for c in PICTURE if c != 'stopped']
ANSWER = solve(**PARAMS)
