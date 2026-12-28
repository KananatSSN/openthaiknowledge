"""Q3: urea and beta-mercaptoethanol on ribonuclease A. The false statement is that disulfide bonds make
secondary structure (ค): hydrogen bonds do, and urea breaks those. The generator asks for the shape left
by each treatment."""

PICTURE = {
    'both added': 'unfolded_reduced',
    'urea only': 'unfolded_linked',
    'reductant removed first': 'scrambled',
    'both removed': 'native',
}
# state: (folded as in life?, number of S-S bonds, are they the pairs found in life?)
FACTS = {
    'native': (True, 4, True),
    'unfolded_linked': (False, 4, True),
    'unfolded_reduced': (False, 0, False),
    'scrambled': (False, 4, False),
}
WANTED = {
    'both added': lambda f: f[1] == 0,
    'urea only': lambda f: not f[0] and f[2],
    'reductant removed first': lambda f: f[1] == 4 and not f[2],
    'both removed': lambda f: f[0],
}


def solve(case='both added', parts=('native', 'unfolded_linked', 'unfolded_reduced', 'scrambled')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both added', parts=('native', 'unfolded_linked', 'unfolded_reduced', 'scrambled')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'both added', "parts": ('native', 'unfolded_linked', 'unfolded_reduced', 'scrambled')}
VARIANTS = [{"case": c, "parts": ('unfolded_reduced', 'native', 'scrambled', 'unfolded_linked')} for c in PICTURE if c != 'both added']
ANSWER = solve(**PARAMS)
