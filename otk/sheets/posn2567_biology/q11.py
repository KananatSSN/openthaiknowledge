"""Q11: AaBbCc x AaBbCc gives a grain with no red allele once in 64 (ก)."""

PICTURE = {
    'rare': 'three_pairs',
    'eighth': 'test_cross',
    'sixteenth': 'two_pairs',
    'same': 'pure_lines',
}
# cross: offspring with 0 to 6 red alleles
FACTS = {
    'three_pairs': (1, 6, 15, 20, 15, 6, 1),
    'test_cross': (1, 3, 3, 1, 0, 0, 0),
    'two_pairs': (1, 4, 6, 4, 1, 0, 0),
    'pure_lines': (0, 0, 0, 1, 0, 0, 0),
}
WANTED = {
    'rare': lambda f: 64 * f[0] == sum(f),
    'eighth': lambda f: 8 * f[0] == sum(f),
    'sixteenth': lambda f: 16 * f[0] == sum(f),
    'same': lambda f: sum(map(bool, f)) == 1,
}


def solve(case='rare', parts=('three_pairs', 'test_cross', 'two_pairs', 'pure_lines')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rare', parts=('three_pairs', 'test_cross', 'two_pairs', 'pure_lines')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Chance of a white grain when each of three Aa-like pairs must give two recessive alleles."""
    return [mark for mark, over in {"ก": 1, "ข": 6, "ค": 15, "ง": 20}.items() if over == 64 // 4 ** 3]


PARAMS = {"case": 'rare', "parts": ('three_pairs', 'test_cross', 'two_pairs', 'pure_lines')}
VARIANTS = [{"case": c, "parts": ('two_pairs', 'three_pairs', 'pure_lines', 'test_cross')} for c in PICTURE if c != 'rare']
ANSWER = solve(**PARAMS)
