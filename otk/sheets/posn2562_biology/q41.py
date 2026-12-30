"""Q41: A, D and E hold; flowering plants make no gametangia, and gametes come by mitosis (ข)."""

PICTURE = {
    'meiosis': 'meiosis',
    'gametes': 'gametes',
    'join': 'join',
    'spore': 'spore',
}
# step: what happens
FACTS = {
    'meiosis': 'halves the chromosomes to make spores',
    'spore': 'one n cell grows into a plant by mitosis',
    'gametes': 'an n plant makes egg and sperm by mitosis',
    'join': 'egg and sperm join into a 2n cell',
}
WANTED = {
    'meiosis': lambda f: "halves" in f,
    'gametes': lambda f: "makes egg" in f,
    'join': lambda f: "join" in f,
    'spore': lambda f: "grows" in f,
}


def solve(case='meiosis', parts=('meiosis', 'spore', 'gametes', 'join')):
    return parts.index(PICTURE[case]) + 1


def check(case='meiosis', parts=('meiosis', 'spore', 'gametes', 'join')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the five statements and match a row of ticks."""
    true = {"A": True,                                      # every plant has a sporophyte with sporangia
            "B": False,                                     # flowering plants have lost their gametangia
            "C": "mitosis" not in FACTS["gametes"], "D": "halves" in FACTS["meiosis"], "E": True}
    rows = {"ก": "CDE", "ข": "ADE", "ค": "CE", "ง": "ABE"}
    return [mark for mark, ticks in rows.items() if set(ticks) == {name for name, holds in true.items() if holds}]


PARAMS = {"case": 'meiosis', "parts": ('meiosis', 'spore', 'gametes', 'join')}
VARIANTS = [{"case": c, "parts": ('gametes', 'meiosis', 'join', 'spore')} for c in PICTURE if c != 'meiosis']
ANSWER = solve(**PARAMS)
