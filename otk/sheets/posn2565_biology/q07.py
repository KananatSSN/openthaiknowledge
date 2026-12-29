"""Q7: without a spindle the chromatids never part, so each chromosome keeps two (ง)."""

PICTURE = {
    'drug': 'scattered',
    'middle': 'lined_up',
    'apart': 'parting',
    'done': 'two_cells',
}
# cell: (spindle, chromatids in each chromosome, cells)
FACTS = {
    'lined_up': (True, 2, 1),
    'scattered': (False, 2, 1),
    'parting': (True, 1, 1),
    'two_cells': (False, 1, 2),
}
WANTED = {
    'drug': lambda f: not f[0] and f[1] == 2,
    'middle': lambda f: f[0] and f[1] == 2,
    'apart': lambda f: f[0] and f[1] == 1,
    'done': lambda f: f[2] == 2,
}


def solve(case='drug', parts=('lined_up', 'scattered', 'parting', 'two_cells')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='drug', parts=('lined_up', 'scattered', 'parting', 'two_cells')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'drug', "parts": ('lined_up', 'scattered', 'parting', 'two_cells')}
VARIANTS = [{"case": c, "parts": ('parting', 'lined_up', 'two_cells', 'scattered')} for c in PICTURE if c != 'drug']
ANSWER = solve(**PARAMS)
