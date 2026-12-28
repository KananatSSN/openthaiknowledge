"""Q5: why can one changed amino acid spoil a whole protein? The sequence decides how the chain folds (ข).
The generator shows four mutants; only one has a single change that spoils the binding site."""

PICTURE = {
    'one change, no work': 'harmful_swap',
    'one change, still works': 'harmless_swap',
    'early stop': 'shortened',
    'silent': 'unchanged',
}
# mutant: (amino acids changed, length out of 12, does the substrate still fit?)
FACTS = {
    'harmful_swap': (1, 12, False),
    'harmless_swap': (1, 12, True),
    'shortened': (0, 7, False),
    'unchanged': (0, 12, True),
}
WANTED = {
    'one change, no work': lambda f: f[0] == 1 and not f[2],
    'one change, still works': lambda f: f[0] == 1 and f[2],
    'early stop': lambda f: f[1] < 12,
    'silent': lambda f: f[0] == 0 and f[1] == 12,
}


def solve(case='one change, no work', parts=('harmful_swap', 'harmless_swap', 'shortened', 'unchanged')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='one change, no work', parts=('harmful_swap', 'harmless_swap', 'shortened', 'unchanged')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'one change, no work', "parts": ('harmful_swap', 'harmless_swap', 'shortened', 'unchanged')}
VARIANTS = [{"case": c, "parts": ('shortened', 'harmful_swap', 'unchanged', 'harmless_swap')} for c in PICTURE if c != 'one change, no work']
ANSWER = solve(**PARAMS)
