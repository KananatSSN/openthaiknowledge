"""Q22: one touch does not shut the trap, which saves energy (ค)."""

PICTURE = {
    'waits': 'one_touch',
    'cage': 'snapped',
    'digests': 'sealed',
    'ready': 'idle',
}
# leaf: (touches on the hairs, how far shut, digestive juice out)
FACTS = {
    'idle': (0, 'open', False),
    'one_touch': (1, 'open', False),
    'snapped': (2, 'caged', False),
    'sealed': (9, 'sealed', True),
}
WANTED = {
    'waits': lambda f: f[0] == 1,
    'cage': lambda f: f[1] == "caged",
    'digests': lambda f: f[2],
    'ready': lambda f: f[0] == 0,
}


def solve(case='waits', parts=('idle', 'one_touch', 'snapped', 'sealed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='waits', parts=('idle', 'one_touch', 'snapped', 'sealed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'waits', "parts": ('idle', 'one_touch', 'snapped', 'sealed')}
VARIANTS = [{"case": c, "parts": ('snapped', 'idle', 'sealed', 'one_touch')} for c in PICTURE if c != 'waits']
ANSWER = solve(**PARAMS)
