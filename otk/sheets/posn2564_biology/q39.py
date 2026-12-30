"""Q39: black bread mould has hyphae without cross walls (ค is the false claim)."""

PICTURE = {
    'zygo': 'mould',
    'basidium': 'mushroom',
    'ascus': 'cup',
    'swims': 'chytrid',
}
# fungus: how it makes spores
FACTS = {
    'mould': 'zygospore where two hyphae without walls meet',
    'mushroom': 'four spores on a basidium',
    'cup': 'eight spores in an ascus',
    'chytrid': 'spores that swim with a tail',
}
WANTED = {
    'zygo': lambda f: "zygospore" in f,
    'basidium': lambda f: "basidium" in f,
    'ascus': lambda f: "ascus" in f,
    'swims': lambda f: "swim" in f,
}


def solve(case='zygo', parts=('mould', 'mushroom', 'cup', 'chytrid')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='zygo', parts=('mould', 'mushroom', 'cup', 'chytrid')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about fungi is false."""
    claims = {"ก": "basidium" in FACTS["mushroom"], "ข": "swim" in FACTS["chytrid"],
              "ค": "without walls" not in FACTS["mould"], "ง": "ascus" in FACTS["cup"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'zygo', "parts": ('mould', 'mushroom', 'cup', 'chytrid')}
VARIANTS = [{"case": c, "parts": ('cup', 'mould', 'chytrid', 'mushroom')} for c in PICTURE if c != 'zygo']
ANSWER = solve(**PARAMS)
