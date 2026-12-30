"""Q14: blue with red spots needs crossing over on both sides of B, so it is rarest (ง)."""

PICTURE = {
    'twice': 'twice',
    'whole': 'whole',
    'near': 'near',
    'far': 'far',
}
# gamete: alleles in the order A, B, C from the parent ABC/abc
FACTS = {
    'whole': 'ABC',
    'near': 'Abc',
    'far': 'ABc',
    'twice': 'AbC',
}
WANTED = {
    'twice': lambda f: swaps(f) == 2,
    'whole': lambda f: swaps(f) == 0,
    'near': lambda f: f[0].isupper() and f[1].islower() and f[2].islower(),
    'far': lambda f: f[1].isupper() and f[2].islower(),
}


def solve(case='twice', parts=('whole', 'near', 'far', 'twice')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='twice', parts=('whole', 'near', 'far', 'twice')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def swaps(gamete):
    """Crossovers needed: places where a capital sits next to a small letter."""
    return sum(a.isupper() != b.isupper() for a, b in zip(gamete, gamete[1:]))


def paper(first=0.08, second=0.12):
    """Chance of each offspring in the options when crossovers are independent."""
    def chance(gamete):
        one, two = (a.isupper() != b.isupper() for a, b in zip(gamete, gamete[1:]))
        return (first if one else 1 - first) * (second if two else 1 - second) / 2
    options = {"ก": "abc", "ข": "ABc", "ค": "aBC", "ง": "AbC"}
    return [min(options, key=lambda mark: chance(options[mark]))]


PARAMS = {"case": 'twice', "parts": ('whole', 'near', 'far', 'twice')}
VARIANTS = [{"case": c, "parts": ('far', 'whole', 'twice', 'near')} for c in PICTURE if c != 'twice']
ANSWER = solve(**PARAMS)
