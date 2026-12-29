"""Q87: every coat listed can occur among the young of some full-coloured and Himalayan pair, so no option is false."""

from itertools import product

PICTURE = {
    'grey': 'chinchilla',
    'white': 'albino',
    'pure': 'all_full',
    'tips': 'himalayan',
}
# litter: coats of the young
FACTS = {
    'all_full': ('full', 'full', 'full', 'full'),
    'himalayan': ('full', 'full', 'himalayan', 'himalayan'),
    'chinchilla': ('full', 'full', 'chinchilla', 'chinchilla'),
    'albino': ('full', 'full', 'himalayan', 'albino'),
}
WANTED = {
    'grey': lambda f: "chinchilla" in f,
    'white': lambda f: "albino" in f,
    'pure': lambda f: set(f) == {"full"},
    'tips': lambda f: set(f) == {"full", "himalayan"},
}


def solve(case='grey', parts=('all_full', 'himalayan', 'chinchilla', 'albino')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='grey', parts=('all_full', 'himalayan', 'chinchilla', 'albino')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Cross every full-coloured genotype with every Himalayan one; list coats that never occur."""
    line = ("C", "cch", "ch", "c")                           # most to least dominant
    coat = lambda a, b: line[min(line.index(a), line.index(b))]
    seen = {coat(a, b) for x, y in product(line, ("ch", "c")) for a in ("C", x) for b in ("ch", y)}
    options = {"ก": "C", "ข": "cch", "ค": "ch", "ง": "c"}
    return [mark for mark, allele in options.items() if allele not in seen]


PARAMS = {"case": 'grey', "parts": ('all_full', 'himalayan', 'chinchilla', 'albino')}
VARIANTS = [{"case": c, "parts": ('chinchilla', 'all_full', 'albino', 'himalayan')} for c in PICTURE if c != 'grey']
ANSWER = solve(**PARAMS)
