"""Q6: tyrosine's ring absorbs light at 280 nm (ข); acidic and basic residues are both high, and without cysteine there is no disulfide."""

PICTURE = {
    'light': 'tyrosine',
    'disulfide': 'cysteine',
    'negative': 'glutamate',
    'positive': 'lysine',
}
# amino acid: (charge of the side chain at pH 7, aromatic ring, sulfur)
FACTS = {
    'glutamate': (-1, False, False),
    'tyrosine': (0, True, False),
    'lysine': (1, False, False),
    'cysteine': (0, False, True),
}
WANTED = {
    'light': lambda f: f[1],
    'disulfide': lambda f: f[2],
    'negative': lambda f: f[0] < 0,
    'positive': lambda f: f[0] > 0,
}


def solve(case='light', parts=('glutamate', 'tyrosine', 'lysine', 'cysteine')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='light', parts=('glutamate', 'tyrosine', 'lysine', 'cysteine')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'light', "parts": ('glutamate', 'tyrosine', 'lysine', 'cysteine')}
VARIANTS = [{"case": c, "parts": ('lysine', 'glutamate', 'cysteine', 'tyrosine')} for c in PICTURE if c != 'light']
ANSWER = solve(**PARAMS)
