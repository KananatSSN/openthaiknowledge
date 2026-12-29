"""Q31: the primary structure is right but the protein does not work, so it was folded wrongly (ข)."""

PICTURE = {
    'misfold': 'tangled',
    'works': 'folded',
    'gene': 'intron_kept',
    'early': 'cut_short',
}
# product: (right amino acids, right length, right fold)
FACTS = {
    'folded': (True, True, True),
    'tangled': (True, True, False),
    'intron_kept': (False, False, False),
    'cut_short': (True, False, False),
}
WANTED = {
    'misfold': lambda f: f[0] and f[1] and not f[2],
    'works': lambda f: f[2],
    'gene': lambda f: not f[0],
    'early': lambda f: f[0] and not f[1],
}


def solve(case='misfold', parts=('folded', 'tangled', 'intron_kept', 'cut_short')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='misfold', parts=('folded', 'tangled', 'intron_kept', 'cut_short')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'misfold', "parts": ('folded', 'tangled', 'intron_kept', 'cut_short')}
VARIANTS = [{"case": c, "parts": ('intron_kept', 'folded', 'cut_short', 'tangled')} for c in PICTURE if c != 'misfold']
ANSWER = solve(**PARAMS)
