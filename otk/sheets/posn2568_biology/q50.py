"""Q50: a Venus flytrap closes by a change of turgor whatever the direction of touch, so it is not a tropism (ข)."""

PICTURE = {
    'nastic': 'trap',
    'coil': 'tendril',
    'down': 'root',
    'sun': 'shoot',
}
# movement: (stimulus, its direction matters)
FACTS = {
    'trap': ('touch', False),
    'tendril': ('touch', True),
    'root': ('gravity', True),
    'shoot': ('light', True),
}
WANTED = {
    'nastic': lambda f: not f[1],
    'coil': lambda f: f[1] and f[0] == "touch",
    'down': lambda f: f[0] == "gravity",
    'sun': lambda f: f[0] == "light",
}


def solve(case='nastic', parts=('trap', 'tendril', 'root', 'shoot')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nastic', parts=('trap', 'tendril', 'root', 'shoot')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'nastic', "parts": ('trap', 'tendril', 'root', 'shoot')}
VARIANTS = [{"case": c, "parts": ('root', 'trap', 'shoot', 'tendril')} for c in PICTURE if c != 'nastic']
ANSWER = solve(**PARAMS)
