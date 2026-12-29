"""Q9: an enzyme lowers the activation energy (ก); in induced fit the active site changes shape too, and a non-competitive inhibitor binds elsewhere."""

PICTURE = {
    'with': 'enzyme_barrier',
    'without': 'barrier',
    'lowered': 'saved',
    'same': 'released',
}
# arrow: (level it starts from, level it ends at)
FACTS = {
    'barrier': (40, 92),
    'enzyme_barrier': (40, 62),
    'saved': (62, 92),
    'released': (40, 15),
}
WANTED = {
    'with': lambda f: f == (40, 62),
    'without': lambda f: f == (40, 92),
    'lowered': lambda f: f == (62, 92),
    'same': lambda f: f[1] < f[0],
}


def solve(case='with', parts=('barrier', 'enzyme_barrier', 'saved', 'released')):
    return parts.index(PICTURE[case]) + 1


def check(case='with', parts=('barrier', 'enzyme_barrier', 'saved', 'released')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'with', "parts": ('barrier', 'enzyme_barrier', 'saved', 'released')}
VARIANTS = [{"case": c, "parts": ('saved', 'barrier', 'released', 'enzyme_barrier')} for c in PICTURE if c != 'with']
ANSWER = solve(**PARAMS)
