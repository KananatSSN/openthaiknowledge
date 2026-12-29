"""Q71: FSH from the pituitary, not a hormone of the hypothalamus, acts on the follicle, so ง is the false claim."""

PICTURE = {
    'body': 'yellow',
    'scar': 'scar',
    'ripe': 'ripe',
    'small': 'small',
}
# part: what it is
FACTS = {
    'small': 'waiting follicle',
    'ripe': 'large follicle with an egg',
    'yellow': 'makes progesterone',
    'scar': 'white scar left behind',
}
WANTED = {
    'body': lambda f: "progesterone" in f,
    'scar': lambda f: "scar" in f,
    'ripe': lambda f: "large" in f,
    'small': lambda f: "waiting" in f,
}


def solve(case='body', parts=('small', 'ripe', 'yellow', 'scar')):
    return parts.index(PICTURE[case]) + 1


def check(case='body', parts=('small', 'ripe', 'yellow', 'scar')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'body', "parts": ('small', 'ripe', 'yellow', 'scar')}
VARIANTS = [{"case": c, "parts": ('yellow', 'small', 'scar', 'ripe')} for c in PICTURE if c != 'body']
ANSWER = solve(**PARAMS)
