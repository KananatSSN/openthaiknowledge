"""Q19: melatonin comes from the pineal gland and does not make melanin (ง)."""

PICTURE = {
    'pineal': 'night',
    'thyroid': 'bone',
    'pancreas': 'liver',
    'pituitary': 'milk',
}
# picture: (hormone, gland that makes it, what the picture shows)
FACTS = {
    'bone': ('calcitonin', 'thyroid', 'calcium goes into bone'),
    'liver': ('insulin', 'pancreas', 'sugar is stored as glycogen'),
    'milk': ('prolactin', 'front pituitary', 'milk is made'),
    'night': ('melatonin', 'pineal', 'the body gets ready for sleep'),
}
WANTED = {
    'pineal': lambda f: f[1] == "pineal",
    'thyroid': lambda f: f[1] == "thyroid",
    'pancreas': lambda f: f[1] == "pancreas",
    'pituitary': lambda f: "pituitary" in f[1],
}


def solve(case='pineal', parts=('bone', 'liver', 'milk', 'night')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pineal', parts=('bone', 'liver', 'milk', 'night')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The row whose gland or job is wrong."""
    rows = {"ก": ("calcitonin", "thyroid"), "ข": ("insulin", "pancreas"), "ค": ("prolactin", "front pituitary"), "ง": ("melatonin", "front pituitary")}
    true = {(name, gland) for name, gland, _ in FACTS.values()}
    return [mark for mark, row in rows.items() if row not in true]


PARAMS = {"case": 'pineal', "parts": ('bone', 'liver', 'milk', 'night')}
VARIANTS = [{"case": c, "parts": ('milk', 'bone', 'night', 'liver')} for c in PICTURE if c != 'pineal']
ANSWER = solve(**PARAMS)
