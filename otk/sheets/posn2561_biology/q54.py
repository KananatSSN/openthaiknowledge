"""Q54: slower yellowing and more side buds point to cytokinin, which speeds cell division (ค)."""

PICTURE = {
    'cytokinin': 'cytokinin',
    'auxin': 'auxin',
    'gibberellin': 'gibberellin',
    'ethylene': 'ethylene',
}
# hormone: what it does
FACTS = {
    'cytokinin': 'side buds sprout and leaves stay green',
    'auxin': 'roots grow from the cutting',
    'gibberellin': 'stem grows very long',
    'ethylene': 'fruit ripens',
}
WANTED = {
    'cytokinin': lambda f: "side buds" in f,
    'auxin': lambda f: "roots" in f,
    'gibberellin': lambda f: "long" in f,
    'ethylene': lambda f: "ripens" in f,
}


def solve(case='cytokinin', parts=('cytokinin', 'auxin', 'gibberellin', 'ethylene')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cytokinin', parts=('cytokinin', 'auxin', 'gibberellin', 'ethylene')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """How the hormone that keeps leaves green and wakes side buds works."""
    name = next(h for h, job in FACTS.items() if "side buds" in job and "green" in job)
    works = {"ก": "auxin", "ข": "auxin", "ค": "cytokinin", "ง": "auxin"}
    return [mark for mark, hormone in works.items() if hormone == name]


PARAMS = {"case": 'cytokinin', "parts": ('cytokinin', 'auxin', 'gibberellin', 'ethylene')}
VARIANTS = [{"case": c, "parts": ('gibberellin', 'cytokinin', 'ethylene', 'auxin')} for c in PICTURE if c != 'cytokinin']
ANSWER = solve(**PARAMS)
