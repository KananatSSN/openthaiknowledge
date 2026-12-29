"""Q69: structure 3 is the human yolk sac, which does not store wastes, so ก is wrong."""

PICTURE = {
    'trade': 'chorion',
    'blood': 'yolk_sac',
    'cushion': 'amnion',
    'link': 'cord',
}
# part: its work
FACTS = {
    'chorion': 'villi trade gases',
    'amnion': 'fluid cushions',
    'yolk_sac': 'first blood cells',
    'cord': 'vessels to the placenta',
}
WANTED = {
    'trade': lambda f: "villi" in f,
    'blood': lambda f: "blood cells" in f,
    'cushion': lambda f: "cushions" in f,
    'link': lambda f: "vessels" in f,
}


def solve(case='trade', parts=('chorion', 'amnion', 'yolk_sac', 'cord')):
    return parts.index(PICTURE[case]) + 1


def check(case='trade', parts=('chorion', 'amnion', 'yolk_sac', 'cord')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'trade', "parts": ('chorion', 'amnion', 'yolk_sac', 'cord')}
VARIANTS = [{"case": c, "parts": ('yolk_sac', 'chorion', 'cord', 'amnion')} for c in PICTURE if c != 'trade']
ANSWER = solve(**PARAMS)
