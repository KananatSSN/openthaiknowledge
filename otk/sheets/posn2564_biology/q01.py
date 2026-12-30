"""Q1: cells at 800 hold four copies of the DNA, so they are the ones in prophase I that cross over (ง)."""

PICTURE = {
    'cross': 'paired',
    'haploid': 'sperm',
    'before': 'resting',
    'during': 'copying',
}
# cells: glow, where a haploid cell gives 200
FACTS = {
    'sperm': 200,
    'resting': 400,
    'copying': 600,
    'paired': 800,
}
WANTED = {
    'cross': lambda f: f / 200 == 4,
    'haploid': lambda f: f / 200 == 1,
    'before': lambda f: f / 200 == 2,
    'during': lambda f: 2 < f / 200 < 4,
}


def solve(case='cross', parts=('sperm', 'resting', 'copying', 'paired')):
    return parts.index(PICTURE[case]) + 1


def check(case='cross', parts=('sperm', 'resting', 'copying', 'paired')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Read each region of the paper's graph as copies of the haploid DNA."""
    copies = {name: glow / FACTS["sperm"] for name, glow in zip("ABCD", (200, 400, 600, 800))}
    claims = {"ก": copies["C"] == 4, "ข": copies["B"] == 1, "ค": copies["A"] >= 2, "ง": copies["D"] == 4}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'cross', "parts": ('sperm', 'resting', 'copying', 'paired')}
VARIANTS = [{"case": c, "parts": ('copying', 'sperm', 'paired', 'resting')} for c in PICTURE if c != 'cross']
ANSWER = solve(**PARAMS)
