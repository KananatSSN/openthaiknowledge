"""Q27: imbibition is water entering the dry seed, not being kept out (ข is wrong)."""

PICTURE = {
    'food': 'endosperm',
    'signal': 'embryo',
    'enzyme': 'aleurone',
    'uptake': 'scutellum',
}
# part: what it does in germination
FACTS = {
    'aleurone': 'releases amylase',
    'endosperm': 'stores starch',
    'embryo': 'sends gibberellin',
    'scutellum': 'absorbs sugar',
}
WANTED = {
    'food': lambda f: f == "stores starch",
    'signal': lambda f: f == "sends gibberellin",
    'enzyme': lambda f: f == "releases amylase",
    'uptake': lambda f: f == "absorbs sugar",
}


def solve(case='food', parts=('aleurone', 'endosperm', 'embryo', 'scutellum')):
    return parts.index(PICTURE[case]) + 1


def check(case='food', parts=('aleurone', 'endosperm', 'embryo', 'scutellum')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'food', "parts": ('aleurone', 'endosperm', 'embryo', 'scutellum')}
VARIANTS = [{"case": c, "parts": ('embryo', 'aleurone', 'scutellum', 'endosperm')} for c in PICTURE if c != 'food']
ANSWER = solve(**PARAMS)
