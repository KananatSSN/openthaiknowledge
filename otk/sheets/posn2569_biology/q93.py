"""Q93: an egg with 3 chromosomes and 20 pg of DNA comes from an animal with 2n = 6. An oogonium in prophase holds four
times the egg's DNA, 80 pg, not 120 pg, so ง is wrong."""

PICTURE = {
    'eighty': 'primary',
    'forty, 2n': 'oogonium',
    'forty, n': 'secondary',
    'twenty': 'ovum',
}
# cell: (chromosomes, chromatids in each, DNA in pg)
FACTS = {
    'oogonium': (6, 1, 40),
    'primary': (6, 2, 80),
    'secondary': (3, 2, 40),
    'ovum': (3, 1, 20),
}
WANTED = {
    'eighty': lambda f: f[2] == 80,
    'forty, 2n': lambda f: f[2] == 40 and f[0] == 6,
    'forty, n': lambda f: f[2] == 40 and f[0] == 3,
    'twenty': lambda f: f[2] == 20,
}


def solve(case='eighty', parts=('oogonium', 'primary', 'secondary', 'ovum')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='eighty', parts=('oogonium', 'primary', 'secondary', 'ovum')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which printed statement is wrong, given an egg with 3 chromosomes and 20 pg of DNA?"""
    chromosomes, dna = 3, 20
    each = dna / chromosomes                                  # DNA in one chromatid
    says = {"ก": (2 * chromosomes, 6), "ข": (2, 2), "ค": (chromosomes * 2 * each, 40), "ง": (2 * chromosomes * 2 * each, 120)}
    return [option for option, (true, printed) in says.items() if abs(true - printed) > 1e-9]


PARAMS = {"case": 'eighty', "parts": ('oogonium', 'primary', 'secondary', 'ovum')}
VARIANTS = [{"case": c, "parts": ('secondary', 'oogonium', 'ovum', 'primary')} for c in PICTURE if c != 'eighty']
ANSWER = solve(**PARAMS)
