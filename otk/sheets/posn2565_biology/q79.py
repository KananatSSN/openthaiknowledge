"""Q79: the bird has stopped heeding twigs, which is habituation (ง)."""

PICTURE = {
    'ignore': 'sticks',
    'imprint': 'ducklings',
    'link': 'bad_meal',
    'inborn': 'gape',
}
# behaviour: what happens
FACTS = {
    'sticks': 'stops heeding a harmless sight',
    'ducklings': 'follows the first thing seen',
    'bad_meal': 'links a sight with a result',
    'gape': 'opens the beak untaught',
}
WANTED = {
    'ignore': lambda f: "stops" in f,
    'imprint': lambda f: "first" in f,
    'link': lambda f: "links" in f,
    'inborn': lambda f: "untaught" in f,
}


def solve(case='ignore', parts=('sticks', 'ducklings', 'bad_meal', 'gape')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ignore', parts=('sticks', 'ducklings', 'bad_meal', 'gape')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ignore', "parts": ('sticks', 'ducklings', 'bad_meal', 'gape')}
VARIANTS = [{"case": c, "parts": ('bad_meal', 'sticks', 'gape', 'ducklings')} for c in PICTURE if c != 'ignore']
ANSWER = solve(**PARAMS)
