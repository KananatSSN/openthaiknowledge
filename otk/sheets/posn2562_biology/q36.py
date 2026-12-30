"""Q36: cones answer light less readily than rods (ข)."""

PICTURE = {
    'no_rods': 'no_rods',
    'no_cones': 'no_cones',
    'slow_rods': 'slow_rods',
    'normal': 'normal',
}
# person: (cones work, minutes until the rods take over, None if never)
FACTS = {
    'normal': (True, 8),
    'no_rods': (True, None),
    'no_cones': (False, 0),
    'slow_rods': (True, 20),
}
WANTED = {
    'no_rods': lambda f: f[1] is None,
    'no_cones': lambda f: not f[0],
    'slow_rods': lambda f: f[1] and f[1] > 15,
    'normal': lambda f: f[0] and f[1] and f[1] < 15,
}


def solve(case='no_rods', parts=('normal', 'no_rods', 'no_cones', 'slow_rods')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='no_rods', parts=('normal', 'no_rods', 'no_cones', 'slow_rods')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The rods end up seeing much weaker light than the cones ever do."""
    weakest = {"cone": 4.0, "rod": 0.6}                     # steps on the plate's scale
    claims = {"ก": False, "ข": weakest["cone"] > weakest["rod"], "ค": False,
              "ง": False}                                   # the lens rounds up for near things
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'no_rods', "parts": ('normal', 'no_rods', 'no_cones', 'slow_rods')}
VARIANTS = [{"case": c, "parts": ('no_cones', 'normal', 'slow_rods', 'no_rods')} for c in PICTURE if c != 'no_rods']
ANSWER = solve(**PARAMS)
