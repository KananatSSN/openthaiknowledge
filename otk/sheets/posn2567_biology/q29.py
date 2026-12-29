"""Q29: a moss spends most of its life haploid, longer than a flowering plant does (ก is wrong)."""

PICTURE = {
    'haploid': 'moss',
    'both_free': 'fern',
    'double': 'flowering',
    'bare': 'pine',
}
# plant: (haploid stage larger, haploid stage lives on its own, makes seeds, double fertilisation)
FACTS = {
    'moss': (True, True, False, False),
    'fern': (False, True, False, False),
    'pine': (False, False, True, False),
    'flowering': (False, False, True, True),
}
WANTED = {
    'haploid': lambda f: f[0],
    'both_free': lambda f: f[1] and not f[0],
    'double': lambda f: f[3],
    'bare': lambda f: f[2] and not f[3],
}


def solve(case='haploid', parts=('moss', 'fern', 'pine', 'flowering')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='haploid', parts=('moss', 'fern', 'pine', 'flowering')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'haploid', "parts": ('moss', 'fern', 'pine', 'flowering')}
VARIANTS = [{"case": c, "parts": ('pine', 'moss', 'flowering', 'fern')} for c in PICTURE if c != 'haploid']
ANSWER = solve(**PARAMS)
