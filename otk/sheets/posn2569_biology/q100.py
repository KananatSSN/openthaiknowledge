"""Q100: natural selection favours the food with the highest net energy, what is gained less what is spent (ค)."""

PICTURE = {
    'best': 'medium',
    'loses': 'huge',
    'eighteen': 'large',
    'four': 'tiny',
}
# clam: (energy in its flesh, energy spent), kJ
FACTS = {
    'tiny': (12, 8),
    'medium': (50, 18),
    'large': (68, 50),
    'huge': (84, 92),
}
WANTED = {
    'best': lambda f: f[0] - f[1] == max(a - b for a, b in FACTS.values()),
    'loses': lambda f: f[0] < f[1],
    'eighteen': lambda f: f[0] - f[1] == 18,
    'four': lambda f: f[0] - f[1] == 4,
}


def solve(case='best', parts=('tiny', 'medium', 'large', 'huge')):
    return parts.index(PICTURE[case]) + 1


def check(case='best', parts=('tiny', 'medium', 'large', 'huge')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'best', "parts": ('tiny', 'medium', 'large', 'huge')}
VARIANTS = [{"case": c, "parts": ('large', 'tiny', 'huge', 'medium')} for c in PICTURE if c != 'best']
ANSWER = solve(**PARAMS)
