"""Q16: the sugar of milk is digested in the small intestine (ก)."""

PICTURE = {
    'brush': 'brush',
    'lacteal': 'lacteal',
    'capillary': 'capillary',
    'droplet': 'droplet',
}
# place: what happens there
FACTS = {
    'brush': 'lactase splits lactose here',
    'capillary': 'takes in glucose and galactose',
    'lacteal': 'takes in fat packets',
    'droplet': 'fat wrapped in bile, still in the gut',
}
WANTED = {
    'brush': lambda f: "lactase" in f,
    'lacteal': lambda f: "packets" in f,
    'capillary': lambda f: "galactose" in f,
    'droplet': lambda f: "bile" in f,
}


def solve(case='brush', parts=('brush', 'capillary', 'lacteal', 'droplet')):
    return parts.index(PICTURE[case]) + 1


def check(case='brush', parts=('brush', 'capillary', 'lacteal', 'droplet')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Follow each part of plain milk, which holds no starch for saliva to work on."""
    claims = {"ก": "lactase" in FACTS["brush"], "ข": False, "ค": "fat" in FACTS["capillary"], "ง": False}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'brush', "parts": ('brush', 'capillary', 'lacteal', 'droplet')}
VARIANTS = [{"case": c, "parts": ('lacteal', 'brush', 'droplet', 'capillary')} for c in PICTURE if c != 'brush']
ANSWER = solve(**PARAMS)
