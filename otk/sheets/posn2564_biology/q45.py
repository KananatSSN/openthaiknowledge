"""Q45: pressure in the tubule pushes back, so more of it slows filtering; 1 and 2 are right (ก)."""

PICTURE = {
    'stopped': 'blocked',
    'most': 'thin',
    'ten': 'usual',
    'three': 'bled',
}
# glomerulus: (blood pushes out, capsule liquid pushes back, blood proteins pull back), mmHg
FACTS = {
    'usual': (55, 15, 30),
    'blocked': (55, 25, 30),
    'bled': (48, 15, 30),
    'thin': (55, 15, 20),
}
WANTED = {
    'stopped': lambda f: net(f) == 0,
    'most': lambda f: net(f) == max(net(g) for g in FACTS.values()),
    'ten': lambda f: net(f) == 10,
    'three': lambda f: net(f) == 3,
}


def solve(case='stopped', parts=('usual', 'blocked', 'bled', 'thin')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='stopped', parts=('usual', 'blocked', 'bled', 'thin')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def net(pressures):
    """What is left to push liquid out of the blood."""
    blood, capsule, proteins = pressures
    return blood - capsule - proteins


def paper():
    """Test the three statements; raise the tubule pressure and see what filtering does."""
    blood, capsule, proteins = FACTS["usual"]
    true = {n for n, holds in {1: True, 2: True, 3: net((blood, capsule + 5, proteins)) > net(FACTS["usual"])}.items() if holds}
    return [mark for mark, said in {"ก": {1, 2}, "ข": {2, 3}, "ค": {1, 3}, "ง": {1, 2, 3}}.items() if said == true]


PARAMS = {"case": 'stopped', "parts": ('usual', 'blocked', 'bled', 'thin')}
VARIANTS = [{"case": c, "parts": ('bled', 'usual', 'thin', 'blocked')} for c in PICTURE if c != 'stopped']
ANSWER = solve(**PARAMS)
