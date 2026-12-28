"""Q115: a lasting, fat-soluble substance builds up at each step, so the stork at the top holds the most (ค)."""

PICTURE = {
    'top': 'stork',
    'maker': 'algae',
    'grazer': 'snail',
    'second': 'small_fish',
}
# member: (feeding level, substance X, ppm)
FACTS = {
    'algae': (1, 0.04),
    'snail': (2, 0.5),
    'small_fish': (3, 3),
    'stork': (4, 25),
}
WANTED = {
    'top': lambda f: f[1] == max(ppm for _, ppm in FACTS.values()),
    'maker': lambda f: f[0] == 1,
    'grazer': lambda f: f[0] == 2,
    'second': lambda f: f[0] == 3,
}


def solve(case='top', parts=('algae', 'snail', 'small_fish', 'stork')):
    return parts.index(PICTURE[case]) + 1


def check(case='top', parts=('algae', 'snail', 'small_fish', 'stork')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'top', "parts": ('algae', 'snail', 'small_fish', 'stork')}
VARIANTS = [{"case": c, "parts": ('small_fish', 'algae', 'stork', 'snail')} for c in PICTURE if c != 'top']
ANSWER = solve(**PARAMS)
