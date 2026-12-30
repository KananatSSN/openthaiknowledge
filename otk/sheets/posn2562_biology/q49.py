"""Q49: the enzyme that makes RNA needs no primer to start (ค)."""

PICTURE = {
    'rna_maker': 'rna_maker',
    'dna_maker': 'dna_maker',
    'back_copier': 'back_copier',
    'rna_copier': 'rna_copier',
}
# enzyme: (template, product, needs a primer)
FACTS = {
    'rna_maker': ('DNA', 'RNA', False),
    'dna_maker': ('DNA', 'DNA', True),
    'back_copier': ('RNA', 'DNA', True),
    'rna_copier': ('RNA', 'RNA', False),
}
WANTED = {
    'rna_maker': lambda f: f[:2] == ("DNA", "RNA"),
    'dna_maker': lambda f: f[:2] == ("DNA", "DNA"),
    'back_copier': lambda f: f[:2] == ("RNA", "DNA"),
    'rna_copier': lambda f: f[:2] == ("RNA", "RNA"),
}


def solve(case='rna_maker', parts=('rna_maker', 'dna_maker', 'back_copier', 'rna_copier')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rna_maker', parts=('rna_maker', 'dna_maker', 'back_copier', 'rna_copier')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about making RNA in bacteria."""
    template, product, primer = FACTS["rna_maker"]
    claims = {"ก": product == "DNA", "ข": product == "DNA", "ค": not primer, "ง": False}     # one strand of each gene is read
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'rna_maker', "parts": ('rna_maker', 'dna_maker', 'back_copier', 'rna_copier')}
VARIANTS = [{"case": c, "parts": ('back_copier', 'rna_maker', 'rna_copier', 'dna_maker')} for c in PICTURE if c != 'rna_maker']
ANSWER = solve(**PARAMS)
