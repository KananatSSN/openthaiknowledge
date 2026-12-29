"""Q7: carbohydrates are built of C, H and O (ก); phospholipids hold P, proteins always hold N, nucleotides hold P but no S."""

PICTURE = {
    'starch': 'carbohydrate',
    'fat': 'fat',
    'protein': 'protein',
    'dna': 'nucleic_acid',
}
# compound: atoms (C, H, O, N, P, S) of a typical one
FACTS = {
    'carbohydrate': (6, 10, 5, 0, 0, 0),
    'fat': (57, 110, 6, 0, 0, 0),
    'protein': (2932, 4614, 898, 780, 0, 39),
    'nucleic_acid': (39, 49, 24, 15, 4, 0),
}
WANTED = {
    'starch': lambda f: not any(f[3:]) and 16 * f[2] > 12 * f[0],
    'fat': lambda f: not any(f[3:]) and 16 * f[2] < 12 * f[0],
    'protein': lambda f: f[5] > 0,
    'dna': lambda f: f[4] > 0,
}


def solve(case='starch', parts=('carbohydrate', 'fat', 'protein', 'nucleic_acid')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='starch', parts=('carbohydrate', 'fat', 'protein', 'nucleic_acid')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'starch', "parts": ('carbohydrate', 'fat', 'protein', 'nucleic_acid')}
VARIANTS = [{"case": c, "parts": ('protein', 'carbohydrate', 'nucleic_acid', 'fat')} for c in PICTURE if c != 'starch']
ANSWER = solve(**PARAMS)
