"""Q49: the first codon AUG pairs with the anticodon 5' CAU 3' (ง)."""

PICTURE = {
    'two': 'two',
    'three': 'three',
    'four': 'four',
    'five': 'five',
}
# strand: its letters, 5' to 3'
FACTS = {
    'two': 'ATGCCATGAGCTAAC',
    'three': 'ATGGCTCGATAAGGC',
    'four': 'ATGAAACCGTTCTAG',
    'five': 'ATGTGGCACGAAGTC',
}
WANTED = {
    'two': lambda f: read(f) == 2,
    'three': lambda f: read(f) == 3,
    'four': lambda f: read(f) == 4,
    'five': lambda f: read(f) == 5,
}


def solve(case='two', parts=('two', 'three', 'four', 'five')):
    return parts.index(PICTURE[case]) + 1


def check(case='two', parts=('two', 'three', 'four', 'five')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def read(strand):
    """Amino acids before the first stop, reading three letters at a time."""
    codons = ["".join(three) for three in zip(*[iter(strand)] * 3)]
    stops = [k for k, codon in enumerate(codons) if codon in {"TAA", "TAG", "TGA"}]
    return stops[0] if stops else len(codons)


def paper():
    """Test the four claims about the printed strand."""
    strand = "ATGACTGGCCGATAACTG"
    other = strand.translate(str.maketrans("ATGC", "TACG"))[::-1]     # written 5' to 3'
    claims = {"ก": strand.startswith(("CTG", "CTA", "TTA")), "ข": read(strand) == 6,
              "ค": other == "TACTGACCGGCTATTGAC", "ง": other[-3:] == "CAT"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'two', "parts": ('two', 'three', 'four', 'five')}
VARIANTS = [{"case": c, "parts": ('four', 'two', 'five', 'three')} for c in PICTURE if c != 'two']
ANSWER = solve(**PARAMS)
