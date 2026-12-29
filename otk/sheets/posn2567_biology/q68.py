"""Q68: the amnion, structures 2 and 6, holds the fluid that lets both groups live fully on land (ก)."""

PICTURE = {
    'water': 'amnion',
    'waste': 'allantois',
    'food': 'yolk_sac',
    'outer': 'chorion',
}
# membrane: its work
FACTS = {
    'amnion': 'fluid round the embryo',
    'allantois': 'stores wastes',
    'yolk_sac': 'holds food',
    'chorion': 'outermost, gases',
}
WANTED = {
    'water': lambda f: "fluid" in f,
    'waste': lambda f: "wastes" in f,
    'food': lambda f: "food" in f,
    'outer': lambda f: "outermost" in f,
}


def solve(case='water', parts=('amnion', 'allantois', 'yolk_sac', 'chorion')):
    return parts.index(PICTURE[case]) + 1


def check(case='water', parts=('amnion', 'allantois', 'yolk_sac', 'chorion')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'water', "parts": ('amnion', 'allantois', 'yolk_sac', 'chorion')}
VARIANTS = [{"case": c, "parts": ('yolk_sac', 'amnion', 'chorion', 'allantois')} for c in PICTURE if c != 'water']
ANSWER = solve(**PARAMS)
