"""Q1: Golgi body, endosome and lysosome work together in digestion inside a cell (ก)."""

PICTURE = {
    'outside': 'mitochondrion',
    'digest': 'lysosome',
    'pack': 'golgi',
    'bring': 'endosome',
}
# organelle: its part in the story
FACTS = {
    'golgi': 'packs the digesting enzymes',
    'endosome': 'brings in what the cell swallowed',
    'lysosome': 'acid bag where the bits are digested',
    'mitochondrion': 'makes ATP from food',
}
WANTED = {
    'outside': lambda f: "ATP" in f,
    'digest': lambda f: "acid" in f,
    'pack': lambda f: "packs" in f,
    'bring': lambda f: "swallowed" in f,
}


def solve(case='outside', parts=('golgi', 'endosome', 'lysosome', 'mitochondrion')):
    return parts.index(PICTURE[case]) + 1


def check(case='outside', parts=('golgi', 'endosome', 'lysosome', 'mitochondrion')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The row whose three structures all take part in digestion."""
    helpers = {"golgi", "endosome", "lysosome"}
    assert helpers == {part for part, work in FACTS.items() if "ATP" not in work}
    rows = {"ก": {"golgi", "lysosome", "endosome"}, "ข": {"er", "golgi", "vacuole"}, "ค": {"er", "golgi", "mitochondrion"}, "ง": {"nuclear membrane", "er", "golgi"}}
    return [mark for mark, row in rows.items() if row <= helpers]


PARAMS = {"case": 'outside', "parts": ('golgi', 'endosome', 'lysosome', 'mitochondrion')}
VARIANTS = [{"case": c, "parts": ('lysosome', 'golgi', 'mitochondrion', 'endosome')} for c in PICTURE if c != 'outside']
ANSWER = solve(**PARAMS)
