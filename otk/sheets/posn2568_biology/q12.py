"""Q12: with ATP synthase blocked, protons no longer flow back, so the gradient across the inner membrane rises (ข)."""

PICTURE = {
    'oligomycin': 'synthase_block',
    'dnp': 'uncoupler',
    'cyanide': 'chain_block',
    'none': 'untreated',
}
# treatment: (electron chain runs, protons can flow back through ATP synthase, protons leak)
FACTS = {
    'untreated': (True, True, False),
    'synthase_block': (True, False, False),
    'uncoupler': (True, True, True),
    'chain_block': (False, True, False),
}
WANTED = {
    'oligomycin': lambda f: not f[1],
    'dnp': lambda f: f[2],
    'cyanide': lambda f: not f[0],
    'none': lambda f: f == (True, True, False),
}


def solve(case='oligomycin', parts=('untreated', 'synthase_block', 'uncoupler', 'chain_block')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='oligomycin', parts=('untreated', 'synthase_block', 'uncoupler', 'chain_block')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'oligomycin', "parts": ('untreated', 'synthase_block', 'uncoupler', 'chain_block')}
VARIANTS = [{"case": c, "parts": ('uncoupler', 'untreated', 'chain_block', 'synthase_block')} for c in PICTURE if c != 'oligomycin']
ANSWER = solve(**PARAMS)
