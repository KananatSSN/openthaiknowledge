"""Q48: the DNA alone decides the next generation, so all parts are type A (ข)."""

PICTURE = {
    'young_a': 'pure_a',
    'young_b': 'pure_b',
    'mixed_a': 'a_in_b',
    'mixed_b': 'b_in_a',
}
# virus: (type of DNA, type of coat)
FACTS = {
    'pure_a': ('A', 'A'),
    'a_in_b': ('A', 'B'),
    'b_in_a': ('B', 'A'),
    'pure_b': ('B', 'B'),
}
WANTED = {
    'young_a': lambda f: f == young(("A", "B")),
    'young_b': lambda f: f == young(("B", "A")),
    'mixed_a': lambda f: f != young(f) and young(f) == ("A", "A"),
    'mixed_b': lambda f: f != young(f) and young(f) == ("B", "B"),
}


def solve(case='young_a', parts=('pure_a', 'a_in_b', 'b_in_a', 'pure_b')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='young_a', parts=('pure_a', 'a_in_b', 'b_in_a', 'pure_b')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def young(virus):
    """The DNA that enters is copied and also codes for the new coat."""
    dna, _ = virus
    return dna, dna


def paper():
    """The option for the young of a virus with DNA A in coat B."""
    options = {"ก": ("A", "B"), "ข": ("A", "A"), "ค": ("B", "A"), "ง": ("B", "B")}
    return [mark for mark, virus in options.items() if virus == young(("A", "B"))]


PARAMS = {"case": 'young_a', "parts": ('pure_a', 'a_in_b', 'b_in_a', 'pure_b')}
VARIANTS = [{"case": c, "parts": ('b_in_a', 'pure_a', 'pure_b', 'a_in_b')} for c in PICTURE if c != 'young_a']
ANSWER = solve(**PARAMS)
