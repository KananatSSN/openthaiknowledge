"""Q20: thymine makes it DNA, and A differs from T, so it is single-stranded (ข)."""

PICTURE = {
    'one_dna': 'single_dna',
    'one_rna': 'single_rna',
    'two_dna': 'double_dna',
    'two_rna': 'double_rna',
}
# nucleic acid: % of A, G, C, and T or U; which of the two it holds
FACTS = {
    'single_dna': (27, 23, 27, 23, 'T'),
    'single_rna': (31, 18, 24, 27, 'U'),
    'double_dna': (29, 21, 21, 29, 'T'),
    'double_rna': (22, 28, 28, 22, 'U'),
}
WANTED = {
    'one_dna': lambda f: f[4] == "T" and f[0] != f[3],
    'one_rna': lambda f: f[4] == "U" and f[0] != f[3],
    'two_dna': lambda f: f[4] == "T" and f[0] == f[3] and f[1] == f[2],
    'two_rna': lambda f: f[4] == "U" and f[0] == f[3] and f[1] == f[2],
}


def solve(case='one_dna', parts=('single_dna', 'single_rna', 'double_dna', 'double_rna')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='one_dna', parts=('single_dna', 'single_rna', 'double_dna', 'double_rna')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'one_dna', "parts": ('single_dna', 'single_rna', 'double_dna', 'double_rna')}
VARIANTS = [{"case": c, "parts": ('double_dna', 'single_dna', 'double_rna', 'single_rna')} for c in PICTURE if c != 'one_dna']
ANSWER = solve(**PARAMS)
