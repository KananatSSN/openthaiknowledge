"""Q94: testosterone is the steroid, with four joined rings (ข)."""

PICTURE = {
    'testis': 'steroid',
    'thyroid': 'iodine',
    'amino': 'amino',
    'peptide': 'peptide',
}
# formula: atoms drawn and closed rings
FACTS = {
    'steroid': {'C': 19, 'N': 0, 'O': 2, 'I': 0, 'rings': 4},
    'iodine': {'C': 15, 'N': 1, 'O': 4, 'I': 4, 'rings': 2},
    'amino': {'C': 5, 'N': 1, 'O': 4, 'I': 0, 'rings': 0},
    'peptide': {'C': 16, 'N': 6, 'O': 4, 'I': 0, 'rings': 3},
}
WANTED = {
    'testis': lambda f: f["rings"] == 4 and not f["N"],
    'thyroid': lambda f: f["I"] > 0,
    'amino': lambda f: f["rings"] == 0 and f["N"] == 1,
    'peptide': lambda f: f["N"] > 3,
}


def solve(case='testis', parts=('steroid', 'iodine', 'amino', 'peptide')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='testis', parts=('steroid', 'iodine', 'amino', 'peptide')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The hormone from the testis is the steroid."""
    options = {"ก": "iodine", "ข": "steroid", "ค": "amino", "ง": "peptide"}
    return [mark for mark, part in options.items() if FACTS[part]["rings"] == 4]


PARAMS = {"case": 'testis', "parts": ('steroid', 'iodine', 'amino', 'peptide')}
VARIANTS = [{"case": c, "parts": ('amino', 'steroid', 'peptide', 'iodine')} for c in PICTURE if c != 'testis']
ANSWER = solve(**PARAMS)
