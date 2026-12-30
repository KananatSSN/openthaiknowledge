"""Q86: 61 codons, not 64, stand for amino acids (ง)."""

from itertools import product


PICTURE = {
    'begin': 'begin',
    'end': 'end',
    'twins': 'twins',
    'only': 'only',
}
# panel: (codons shown, amino acid or None, what they do)
FACTS = {
    'begin': (('AUG',), 'Met', 'starts the chain'),
    'end': (('UAA',), None, 'stops the chain'),
    'twins': (('GCU', 'GCA'), 'Ala', 'two codons for one amino acid'),
    'only': (('UGG',), 'Trp', 'the only codon of its amino acid'),
}
WANTED = {
    'begin': lambda f: "starts" in f[2],
    'end': lambda f: f[1] is None,
    'twins': lambda f: len(f[0]) == 2,
    'only': lambda f: f[1] == "Trp",
}


def solve(case='begin', parts=('begin', 'end', 'twins', 'only')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='begin', parts=('begin', 'end', 'twins', 'only')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


#: Standard genetic code, codons in the order U, C, A, G; * marks a stop.
CODE = dict(zip(("".join(word) for word in product("UCAG", repeat=3)),
                "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG", strict=True))


def paper():
    """The false claim about what DNA does."""
    letter = {"Met": "M", "Ala": "A", "Trp": "W", None: "*"}
    assert all(CODE[codon] == letter[acid] for codons, acid, _ in FACTS.values() for codon in codons)
    meaning = sum(acid != "*" for acid in CODE.values())
    claims = {"ก": True, "ข": True, "ค": all(len(codon) == 3 for codon in CODE), "ง": meaning == 64}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'begin', "parts": ('begin', 'end', 'twins', 'only')}
VARIANTS = [{"case": c, "parts": ('twins', 'begin', 'only', 'end')} for c in PICTURE if c != 'begin']
ANSWER = solve(**PARAMS)
