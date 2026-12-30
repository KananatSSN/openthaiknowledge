"""Q89: homologous parts share an origin, whether or not they share a job (ง)."""

PICTURE = {
    'changed': 'arm_fin',
    'analogous': 'wings',
    'kept': 'hands',
    'neither': 'wing_leg',
}
# pair: (same origin?, same job?)
FACTS = {
    'arm_fin': (True, False),
    'wings': (False, True),
    'hands': (True, True),
    'wing_leg': (False, False),
}
WANTED = {
    'changed': lambda f: f == (True, False),
    'analogous': lambda f: f == (False, True),
    'kept': lambda f: f == (True, True),
    'neither': lambda f: f == (False, False),
}


def solve(case='changed', parts=('arm_fin', 'wings', 'hands', 'wing_leg')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='changed', parts=('arm_fin', 'wings', 'hands', 'wing_leg')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What homologous means."""
    jobs = {job for origin, job in FACTS.values() if origin}  # what the pairs of one origin do
    options = {"ก": (False, {True}), "ข": (False, {False}), "ค": (True, {False}), "ง": (True, {True, False})}
    return [mark for mark, said in options.items() if said == (True, jobs)]


PARAMS = {"case": 'changed', "parts": ('arm_fin', 'wings', 'hands', 'wing_leg')}
VARIANTS = [{"case": c, "parts": ('hands', 'arm_fin', 'wing_leg', 'wings')} for c in PICTURE if c != 'changed']
ANSWER = solve(**PARAMS)
