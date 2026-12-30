"""Q36: the breathing rhythm is set by the medulla (and pons), not the hypothalamus (ข)."""

PICTURE = {
    'breath': 'medulla',
    'heat': 'hypothalamus',
    'balance': 'cerebellum',
    'gland': 'pituitary',
}
# part: what it does
FACTS = {
    'hypothalamus': 'keeps body heat, thirst and hunger in range',
    'medulla': 'sets the rhythm of breathing',
    'cerebellum': 'keeps balance',
    'pituitary': 'gland that hangs below and releases hormones',
}
WANTED = {
    'breath': lambda f: "breathing" in f,
    'heat': lambda f: "body heat" in f,
    'balance': lambda f: "balance" in f,
    'gland': lambda f: "gland" in f,
}


def solve(case='breath', parts=('hypothalamus', 'medulla', 'cerebellum', 'pituitary')):
    return parts.index(PICTURE[case]) + 1


def check(case='breath', parts=('hypothalamus', 'medulla', 'cerebellum', 'pituitary')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """School-book duties of the hypothalamus; the odd one out is not among them."""
    duties = {"heart beat", "body heat", "blood pressure", "thirst", "hunger", "sleep"}
    options = {"ก": "heart beat", "ข": "breathing rate", "ค": "body heat", "ง": "blood pressure"}
    return [mark for mark, work in options.items() if work not in duties]


PARAMS = {"case": 'breath', "parts": ('hypothalamus', 'medulla', 'cerebellum', 'pituitary')}
VARIANTS = [{"case": c, "parts": ('cerebellum', 'hypothalamus', 'pituitary', 'medulla')} for c in PICTURE if c != 'breath']
ANSWER = solve(**PARAMS)
