"""Q56: NADP+ is the last to take the electrons (ง)."""

PICTURE = {
    'last': 'nadp',
    'giver': 'water',
    'two': 'first',
    'one': 'second',
}
# part: its work
FACTS = {
    'water': 'gives electrons',
    'first': 'photosystem beside the water splitter',
    'second': 'photosystem that lights them again',
    'nadp': 'takes them last',
}
WANTED = {
    'last': lambda f: "last" in f,
    'giver': lambda f: "gives" in f,
    'two': lambda f: "splitter" in f,
    'one': lambda f: "again" in f,
}


def solve(case='last', parts=('water', 'first', 'second', 'nadp')):
    return parts.index(PICTURE[case]) + 1


def check(case='last', parts=('water', 'first', 'second', 'nadp')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'last', "parts": ('water', 'first', 'second', 'nadp')}
VARIANTS = [{"case": c, "parts": ('second', 'water', 'nadp', 'first')} for c in PICTURE if c != 'last']
ANSWER = solve(**PARAMS)
