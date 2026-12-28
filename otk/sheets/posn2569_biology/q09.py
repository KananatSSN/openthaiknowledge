"""Q9: colchicine stops tubulin from joining into microtubules, so the spindle cannot pull the chromosomes
apart in anaphase (ค)."""

PICTURE = {
    'colchicine': 'spindle',
    'actin with myosin': 'cleavage_ring',
    'actin core': 'microvilli',
    'keratin': 'hemidesmosome',
}
# job: (protein, does it move something?)
FACTS = {
    'spindle': ('tubulin', True),
    'cleavage_ring': ('actin', True),
    'microvilli': ('actin', False),
    'hemidesmosome': ('keratin', False),
}
WANTED = {
    'colchicine': lambda f: f[0] == "tubulin",
    'actin with myosin': lambda f: f == ("actin", True),
    'actin core': lambda f: f == ("actin", False),
    'keratin': lambda f: f[0] == "keratin",
}


def solve(case='colchicine', parts=('spindle', 'cleavage_ring', 'microvilli', 'hemidesmosome')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='colchicine', parts=('spindle', 'cleavage_ring', 'microvilli', 'hemidesmosome')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'colchicine', "parts": ('spindle', 'cleavage_ring', 'microvilli', 'hemidesmosome')}
VARIANTS = [{"case": c, "parts": ('microvilli', 'spindle', 'hemidesmosome', 'cleavage_ring')} for c in PICTURE if c != 'colchicine']
ANSWER = solve(**PARAMS)
