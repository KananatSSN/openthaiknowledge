"""Q66: thyroxine drives the change from ammonia to urea (ก)."""

PICTURE = {
    'change': 'legs',
    'adult': 'adult',
    'young': 'tadpole',
    'removed': 'no_gland',
}
# frog: (thyroxine level, urea in the waste), 0 to 4
FACTS = {
    'tadpole': (1, 0),
    'legs': (4, 2),
    'adult': (2, 4),
    'no_gland': (0, 0),
}
WANTED = {
    'change': lambda f: f[0] == 4,
    'adult': lambda f: f[1] == 4,
    'young': lambda f: f == (1, 0),
    'removed': lambda f: f[0] == 0,
}


def solve(case='change', parts=('tadpole', 'legs', 'adult', 'no_gland')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='change', parts=('tadpole', 'legs', 'adult', 'no_gland')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'change', "parts": ('tadpole', 'legs', 'adult', 'no_gland')}
VARIANTS = [{"case": c, "parts": ('adult', 'tadpole', 'no_gland', 'legs')} for c in PICTURE if c != 'change']
ANSWER = solve(**PARAMS)
