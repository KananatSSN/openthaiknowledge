"""Q18: rising carbon dioxide makes a new runner breathe faster (ข)."""

PICTURE = {
    'run': 'running',
    'thin': 'mountain',
    'over': 'overbreathing',
    'calm': 'rest',
}
# arterial blood: (carbon dioxide, oxygen) in mmHg
FACTS = {
    'running': (48, 96),
    'rest': (40, 98),
    'mountain': (28, 50),
    'overbreathing': (22, 106),
}
WANTED = {
    'run': lambda f: f[0] > 45,
    'thin': lambda f: f[1] < 60,
    'over': lambda f: f[0] < 35 and f[1] > 80,
    'calm': lambda f: 35 <= f[0] <= 45,
}


def solve(case='run', parts=('running', 'rest', 'mountain', 'overbreathing')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='run', parts=('running', 'rest', 'mountain', 'overbreathing')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'run', "parts": ('running', 'rest', 'mountain', 'overbreathing')}
VARIANTS = [{"case": c, "parts": ('mountain', 'running', 'overbreathing', 'rest')} for c in PICTURE if c != 'run']
ANSWER = solve(**PARAMS)
