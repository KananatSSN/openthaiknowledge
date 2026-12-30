"""Q9: a lipid is not a chain of repeated fatty acids (ง)."""

PICTURE = {
    'nochain': 'fat',
    'glucose': 'amylose',
    'amino': 'globin',
    'nucleotide': 'rna',
}
# molecule: (its pieces, is it one long chain of them?)
FACTS = {
    'amylose': ('glucose', True),
    'globin': ('amino acid', True),
    'rna': ('nucleotide', True),
    'fat': ('fatty acid and glycerol', False),
}
WANTED = {
    'nochain': lambda f: not f[1],
    'glucose': lambda f: f[0] == "glucose",
    'amino': lambda f: "amino" in f[0],
    'nucleotide': lambda f: "nucleotide" in f[0],
}


def solve(case='nochain', parts=('amylose', 'globin', 'rna', 'fat')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nochain', parts=('amylose', 'globin', 'rna', 'fat')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The pair whose second member is not a monomer of the first."""
    options = {"ก": "amylose", "ข": "globin", "ค": "rna", "ง": "fat"}
    return [mark for mark, name in options.items() if not FACTS[name][1]]


PARAMS = {"case": 'nochain', "parts": ('amylose', 'globin', 'rna', 'fat')}
VARIANTS = [{"case": c, "parts": ('rna', 'amylose', 'fat', 'globin')} for c in PICTURE if c != 'nochain']
ANSWER = solve(**PARAMS)
