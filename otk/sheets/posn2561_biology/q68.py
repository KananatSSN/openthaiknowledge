"""Q68: a dog embryo's urea crosses the chorion into its mother's blood (ง)."""

PICTURE = {
    'cross': 'villi',
    'cord': 'cord',
    'mother': 'pool',
    'bag': 'bag',
}
# part: what it is
FACTS = {
    'villi': 'fingers of chorion where waste crosses',
    'cord': 'blood pipes between embryo and chorion',
    'pool': "mother's blood that takes the waste away",
    'bag': 'water round the embryo',
}
WANTED = {
    'cross': lambda f: "crosses" in f,
    'cord': lambda f: "pipes" in f,
    'mother': lambda f: "mother" in f,
    'bag': lambda f: "round" in f,
}


def solve(case='cross', parts=('villi', 'cord', 'pool', 'bag')):
    return parts.index(PICTURE[case]) + 1


def check(case='cross', parts=('villi', 'cord', 'pool', 'bag')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The animal whose waste leaves through the chorion."""
    grows_in = {"ก": "egg", "ข": "water", "ค": "egg", "ง": "womb"}
    route = {"egg": "stored in the allantois", "water": "straight into the water", "womb": FACTS["villi"]}
    return [mark for mark, place in grows_in.items() if "chorion" in route[place]]


PARAMS = {"case": 'cross', "parts": ('villi', 'cord', 'pool', 'bag')}
VARIANTS = [{"case": c, "parts": ('pool', 'villi', 'bag', 'cord')} for c in PICTURE if c != 'cross']
ANSWER = solve(**PARAMS)
