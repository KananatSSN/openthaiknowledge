"""Q84: a reflex runs through both the central and the peripheral nervous system (ง). Many reflexes pass through the
spinal cord and move skeletal muscle, and they are found at many joints."""

PICTURE = {
    'central': 'relay',
    'first': 'sensory',
    'out': 'motor',
    'acts': 'effector',
}
# part: (order in the arc, wholly inside the central nervous system?)
FACTS = {
    'sensory': (1, False),
    'relay': (2, True),
    'motor': (3, False),
    'effector': (4, False),
}
WANTED = {
    'central': lambda f: f[1],
    'first': lambda f: f[0] == 1,
    'out': lambda f: f[0] == 3,
    'acts': lambda f: f[0] == 4,
}


def solve(case='central', parts=('sensory', 'relay', 'motor', 'effector')):
    return parts.index(PICTURE[case]) + 1


def check(case='central', parts=('sensory', 'relay', 'motor', 'effector')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'central', "parts": ('sensory', 'relay', 'motor', 'effector')}
VARIANTS = [{"case": c, "parts": ('motor', 'sensory', 'effector', 'relay')} for c in PICTURE if c != 'central']
ANSWER = solve(**PARAMS)
