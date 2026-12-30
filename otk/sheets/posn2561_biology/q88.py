"""Q88: PCR uses deoxyribonucleotides, not ribonucleotides (ข)."""

PICTURE = {
    'works': 'full',
    'primer': 'no_primer',
    'enzyme': 'no_enzyme',
    'letters': 'wrong_letters',
}
# tube: (template, primers, heat-proof polymerase, kind of nucleotide)
FACTS = {
    'full': (True, True, True, 'DNA'),
    'no_primer': (True, False, True, 'DNA'),
    'no_enzyme': (True, True, False, 'DNA'),
    'wrong_letters': (True, True, True, 'RNA'),
}
WANTED = {
    'works': lambda f: f == (True, True, True, "DNA"),
    'primer': lambda f: not f[1],
    'enzyme': lambda f: not f[2],
    'letters': lambda f: f[3] == "RNA",
}


def solve(case='works', parts=('full', 'no_primer', 'no_enzyme', 'wrong_letters')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='works', parts=('full', 'no_primer', 'no_enzyme', 'wrong_letters')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The thing that does not belong in a PCR tube."""
    template, primers, enzyme, letters = FACTS["full"]
    options = {"ก": enzyme, "ข": letters == "RNA", "ค": primers, "ง": template}
    return [mark for mark, belongs in options.items() if not belongs]


PARAMS = {"case": 'works', "parts": ('full', 'no_primer', 'no_enzyme', 'wrong_letters')}
VARIANTS = [{"case": c, "parts": ('no_enzyme', 'full', 'wrong_letters', 'no_primer')} for c in PICTURE if c != 'works']
ANSWER = solve(**PARAMS)
