"""Q63: phloem sap carries sucrose, amino acids and phosphate (ข)."""

PICTURE = {
    'sap': 'sieve',
    'water': 'wood',
    'honey': 'drop',
    'cover': 'skin',
}
# part: what it is
FACTS = {
    'sieve': 'sweet sap under pressure',
    'wood': 'water and minerals under pull',
    'drop': 'sugar the insect cannot use',
    'skin': 'cover with no sap',
}
WANTED = {
    'sap': lambda f: "pressure" in f,
    'water': lambda f: "pull" in f,
    'honey': lambda f: "insect" in f,
    'cover': lambda f: "cover" in f,
}


def solve(case='sap', parts=('sieve', 'wood', 'drop', 'skin')):
    return parts.index(PICTURE[case]) + 1


def check(case='sap', parts=('sieve', 'wood', 'drop', 'skin')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sap', "parts": ('sieve', 'wood', 'drop', 'skin')}
VARIANTS = [{"case": c, "parts": ('drop', 'sieve', 'skin', 'wood')} for c in PICTURE if c != 'sap']
ANSWER = solve(**PARAMS)
