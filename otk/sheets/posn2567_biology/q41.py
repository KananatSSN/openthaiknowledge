"""Q41: monilophytes make spores; it is spermatophytes that make seeds (ง is wrong)."""

PICTURE = {
    'spores': 'fern',
    'one_vein': 'clubmoss',
    'naked': 'ginkgo',
    'covered': 'bean',
}
# plant: (veins in a leaf, makes seeds, ovary round the seeds)
FACTS = {
    'clubmoss': ('one', False, False),
    'fern': ('many', False, False),
    'ginkgo': ('many', True, False),
    'bean': ('many', True, True),
}
WANTED = {
    'spores': lambda f: f == ("many", False, False),
    'one_vein': lambda f: f[0] == "one",
    'naked': lambda f: f[1] and not f[2],
    'covered': lambda f: f[2],
}


def solve(case='spores', parts=('clubmoss', 'fern', 'ginkgo', 'bean')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='spores', parts=('clubmoss', 'fern', 'ginkgo', 'bean')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'spores', "parts": ('clubmoss', 'fern', 'ginkgo', 'bean')}
VARIANTS = [{"case": c, "parts": ('ginkgo', 'clubmoss', 'bean', 'fern')} for c in PICTURE if c != 'spores']
ANSWER = solve(**PARAMS)
