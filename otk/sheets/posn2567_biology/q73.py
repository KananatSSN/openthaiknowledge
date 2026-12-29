"""Q73: 35 of 200 joules become new body, 17.5 per cent (ก)."""

PICTURE = {
    'frog': 'snake',
    'best': 'fish',
    'warm': 'bird',
    'waste': 'caterpillar',
}
# animal: joules left in faeces, spent in respiration, built into the body
FACTS = {
    'snake': (100, 65, 35),
    'bird': (40, 158, 2),
    'caterpillar': (120, 50, 30),
    'fish': (40, 118, 42),
}
WANTED = {
    'frog': lambda f: f[2] / sum(f) == 0.175,
    'best': lambda f: f[2] / sum(f) > 0.2,
    'warm': lambda f: f[1] / sum(f) > 0.7,
    'waste': lambda f: f[0] > 100,
}


def solve(case='frog', parts=('snake', 'bird', 'caterpillar', 'fish')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='frog', parts=('snake', 'bird', 'caterpillar', 'fish')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option equal to new body over food eaten."""
    eaten, faeces, respired = 200, 100, 65
    share = 100 * (eaten - faeces - respired) / eaten
    return [mark for mark, value in {"ก": 17.5, "ข": 35, "ค": 50, "ง": 53.8}.items() if abs(share - value) < 0.05]


PARAMS = {"case": 'frog', "parts": ('snake', 'bird', 'caterpillar', 'fish')}
VARIANTS = [{"case": c, "parts": ('caterpillar', 'snake', 'fish', 'bird')} for c in PICTURE if c != 'frog']
ANSWER = solve(**PARAMS)
