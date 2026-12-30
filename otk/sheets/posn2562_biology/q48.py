"""Q48: only 61 of the 64 codons stand for amino acids (ก is false)."""

PICTURE = {
    'start': 'start',
    'stop': 'stop',
    'single': 'single',
    'four': 'four',
}
# codon: (letters on the messenger, what it stands for)
FACTS = {
    'start': ('AUG', 'Met'),
    'stop': ('UAA', 'Stop'),
    'single': ('UGG', 'Trp'),
    'four': ('GGU', 'Gly'),
}
WANTED = {
    'start': lambda f: f[0] == "AUG",
    'stop': lambda f: meaning(f[0]) == "Stop",
    'single': lambda f: f[0] == "UGG",
    'four': lambda f: f[0][:2] == "GG",
}


def solve(case='start', parts=('start', 'stop', 'single', 'four')):
    return parts.index(PICTURE[case]) + 1


def check(case='start', parts=('start', 'stop', 'single', 'four')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


TABLE = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
LONG = {"M": "Met", "*": "Stop", "W": "Trp", "G": "Gly"}


def meaning(codon):
    """The standard code, in the order U, C, A, G."""
    one, two, three = ("UCAG".index(letter) for letter in codon)
    return LONG.get(TABLE[16 * one + 4 * two + three], "other")


def paper():
    """Count the codons that stand for an amino acid."""
    assert all(meaning(codon) == name for codon, name in FACTS.values())
    coding = sum(letter != "*" for letter in TABLE)
    claims = {"ก": coding == 64, "ข": True, "ค": True, "ง": len(TABLE) == 4 ** 3}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'start', "parts": ('start', 'stop', 'single', 'four')}
VARIANTS = [{"case": c, "parts": ('single', 'start', 'four', 'stop')} for c in PICTURE if c != 'start']
ANSWER = solve(**PARAMS)
