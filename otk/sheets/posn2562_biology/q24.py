"""Q24: the embryo sac of a flowering plant makes no archegonium (ข is false)."""

PICTURE = {
    'coat': 'coat',
    'stone': 'stone',
    'flesh': 'flesh',
    'skin': 'skin',
}
# part: what it grew from
FACTS = {
    'skin': 'outer layer of the fruit wall',
    'flesh': 'middle layer of the fruit wall',
    'stone': 'inner layer of the fruit wall',
    'coat': 'grew from the skin of the ovule',
}
WANTED = {
    'coat': lambda f: "ovule" in f,
    'stone': lambda f: "inner" in f,
    'flesh': lambda f: "middle" in f,
    'skin': lambda f: "outer" in f,
}


def solve(case='coat', parts=('skin', 'flesh', 'stone', 'coat')):
    return parts.index(PICTURE[case]) + 1


def check(case='coat', parts=('skin', 'flesh', 'stone', 'coat')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims on seeds and fruits of flowering plants."""
    claims = {"ก": 1 + (1 + 1) == 3, "ข": False,           # three cells round the egg stand where an archegonium would be
              "ค": sum("fruit wall" in work for work in FACTS.values()) == 3, "ง": "ovule" in FACTS["coat"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'coat', "parts": ('skin', 'flesh', 'stone', 'coat')}
VARIANTS = [{"case": c, "parts": ('stone', 'skin', 'coat', 'flesh')} for c in PICTURE if c != 'coat']
ANSWER = solve(**PARAMS)
