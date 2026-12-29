"""Q80: LH peaks at ovulation (C) and progesterone when the lining is thickest (D), so ง."""

PICTURE = {
    'surge': 'ovulation',
    'yellow': 'luteal',
    'low': 'shedding',
    'grow': 'rebuilding',
}
# time: (day, hormone that stands out)
FACTS = {
    'shedding': (1.5, 'none'),
    'rebuilding': (8, 'estrogen'),
    'ovulation': (14, 'LH'),
    'luteal': (21.6, 'progesterone'),
}
WANTED = {
    'surge': lambda f: f[1] == "LH",
    'yellow': lambda f: f[1] == "progesterone",
    'low': lambda f: f[1] == "none",
    'grow': lambda f: f[1] == "estrogen",
}


def solve(case='surge', parts=('shedding', 'rebuilding', 'ovulation', 'luteal')):
    return parts.index(PICTURE[case]) + 1


def check(case='surge', parts=('shedding', 'rebuilding', 'ovulation', 'luteal')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'surge', "parts": ('shedding', 'rebuilding', 'ovulation', 'luteal')}
VARIANTS = [{"case": c, "parts": ('ovulation', 'shedding', 'luteal', 'rebuilding')} for c in PICTURE if c != 'surge']
ANSWER = solve(**PARAMS)
