"""Q69: the amnion cushions the embryo and keeps it wet (ง)."""

PICTURE = {
    'cushion': 'amnion',
    'outer': 'chorion',
    'food': 'yolk_sac',
    'waste': 'allantois',
}
# membrane: what it does
FACTS = {
    'amnion': 'bag of water that cushions and keeps the embryo wet',
    'chorion': 'outermost skin under the shell, trades gases',
    'yolk_sac': 'holds the food',
    'allantois': 'stores the waste',
}
WANTED = {
    'cushion': lambda f: "cushions" in f,
    'outer': lambda f: "outermost" in f,
    'food': lambda f: "food" in f,
    'waste': lambda f: "waste" in f,
}


def solve(case='cushion', parts=('amnion', 'chorion', 'yolk_sac', 'allantois')):
    return parts.index(PICTURE[case]) + 1


def check(case='cushion', parts=('amnion', 'chorion', 'yolk_sac', 'allantois')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The membrane that cushions the embryo and saves its water."""
    options = {"ก": "chorion", "ข": "yolk_sac", "ค": "allantois", "ง": "amnion"}
    return [mark for mark, name in options.items() if "cushions" in FACTS[name] and "wet" in FACTS[name]]


PARAMS = {"case": 'cushion', "parts": ('amnion', 'chorion', 'yolk_sac', 'allantois')}
VARIANTS = [{"case": c, "parts": ('yolk_sac', 'amnion', 'allantois', 'chorion')} for c in PICTURE if c != 'cushion']
ANSWER = solve(**PARAMS)
