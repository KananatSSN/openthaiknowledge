"""Q17: most starch becomes simple sugar in the small intestine (ข)."""

PICTURE = {
    'starch': 'starch',
    'fat': 'fat',
    'grass': 'grass',
    'protein': 'protein',
}
# picture: what makes the food smaller
FACTS = {
    'starch': 'enzyme cuts starch into sugar',
    'protein': 'enzyme cuts protein into amino acids',
    'fat': 'bile only breaks a big drop into small ones',
    'grass': 'enzyme from a microbe cuts cellulose',
}
WANTED = {
    'starch': lambda f: "starch" in f,
    'fat': lambda f: "only" in f,
    'grass': lambda f: "microbe" in f,
    'protein': lambda f: "amino" in f,
}


def solve(case='starch', parts=('starch', 'protein', 'fat', 'grass')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='starch', parts=('starch', 'protein', 'fat', 'grass')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims on digestion."""
    claims = {"ก": False,                                   # lipase comes from the pancreas; the liver makes bile
              "ข": "starch" in FACTS["starch"], "ง": "microbe" not in FACTS["grass"]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'starch', "parts": ('starch', 'protein', 'fat', 'grass')}
VARIANTS = [{"case": c, "parts": ('fat', 'starch', 'grass', 'protein')} for c in PICTURE if c != 'starch']
ANSWER = solve(**PARAMS)
