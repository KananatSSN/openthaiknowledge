"""Q71: with cholinesterase blocked, acetylcholine piles up at synapses (ค)."""

PICTURE = {
    'poison': 'enzyme_blocked',
    'held': 'no_release',
    'plug': 'receptor_blocked',
    'well': 'usual',
}
# synapse: (transmitter in the gap, enzyme working, receptors free)
FACTS = {
    'usual': (6, True, True),
    'enzyme_blocked': (20, False, True),
    'no_release': (0, True, True),
    'receptor_blocked': (6, True, False),
}
WANTED = {
    'poison': lambda f: not f[1],
    'held': lambda f: f[0] == 0,
    'plug': lambda f: not f[2],
    'well': lambda f: f == (6, True, True),
}


def solve(case='poison', parts=('usual', 'enzyme_blocked', 'no_release', 'receptor_blocked')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='poison', parts=('usual', 'enzyme_blocked', 'no_release', 'receptor_blocked')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'poison', "parts": ('usual', 'enzyme_blocked', 'no_release', 'receptor_blocked')}
VARIANTS = [{"case": c, "parts": ('no_release', 'usual', 'receptor_blocked', 'enzyme_blocked')} for c in PICTURE if c != 'poison']
ANSWER = solve(**PARAMS)
