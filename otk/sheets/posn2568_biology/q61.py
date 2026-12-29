"""Q61: animals that dive deep slow their hearts to spare oxygen (ก)."""

PICTURE = {
    'slowest': 'deep',
    'slowing': 'going_down',
    'refill': 'back_up',
    'rest': 'before',
}
# moment: (heartbeats in ten seconds, under water)
FACTS = {
    'before': (10, False),
    'going_down': (5, True),
    'deep': (2, True),
    'back_up': (14, False),
}
WANTED = {
    'slowest': lambda f: f[0] == 2,
    'slowing': lambda f: f[1] and f[0] > 2,
    'refill': lambda f: f[0] > 10,
    'rest': lambda f: not f[1] and f[0] == 10,
}


def solve(case='slowest', parts=('before', 'going_down', 'deep', 'back_up')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='slowest', parts=('before', 'going_down', 'deep', 'back_up')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'slowest', "parts": ('before', 'going_down', 'deep', 'back_up')}
VARIANTS = [{"case": c, "parts": ('deep', 'before', 'back_up', 'going_down')} for c in PICTURE if c != 'slowest']
ANSWER = solve(**PARAMS)
