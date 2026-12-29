"""Q27: in a dihybrid cross the F2 shows combinations seen in neither P nor F1 (ข)."""

PICTURE = {
    'new': 'two_traits',
    'back': 'one_trait',
    'tester': 'test_cross',
    'pure': 'pure_line',
}
# cross: (kinds in P, kinds in F1, kinds in the last generation), each kind as round? yellow?
FACTS = {
    'one_trait': ({'10', '11'}, {'11'}, {'10', '11'}),
    'two_traits': ({'00', '11'}, {'11'}, {'10', '01', '00', '11'}),
    'test_cross': ({'10', '11'}, {'10', '11'}, {'10', '11'}),
    'pure_line': ({'11'}, {'11'}, {'11'}),
}
WANTED = {
    'new': lambda f: bool(f[2] - f[0] - f[1]),
    'back': lambda f: f[2] == f[0] and len(f[1]) == 1 and len(f[2]) == 2,
    'tester': lambda f: len(f[1]) == 2,
    'pure': lambda f: len(f[2]) == 1,
}


def solve(case='new', parts=('one_trait', 'two_traits', 'test_cross', 'pure_line')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='new', parts=('one_trait', 'two_traits', 'test_cross', 'pure_line')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'new', "parts": ('one_trait', 'two_traits', 'test_cross', 'pure_line')}
VARIANTS = [{"case": c, "parts": ('test_cross', 'one_trait', 'pure_line', 'two_traits')} for c in PICTURE if c != 'new']
ANSWER = solve(**PARAMS)
