"""Q26: dark hard wood at the centre that no longer carries water is heartwood, not sapwood (ง is the wrong statement)."""

PICTURE = {
    'old': 'heartwood',
    'young': 'sapwood',
    'divide': 'cambium',
    'cover': 'bark',
}
# part: what it is
FACTS = {
    'heartwood': 'dark, no longer carries water',
    'sapwood': 'pale, carries water',
    'cambium': 'dividing layer',
    'bark': 'all outside the dividing layer',
}
WANTED = {
    'old': lambda f: "no longer" in f,
    'young': lambda f: "pale" in f,
    'divide': lambda f: f == "dividing layer",
    'cover': lambda f: "outside" in f,
}


def solve(case='old', parts=('heartwood', 'sapwood', 'cambium', 'bark')):
    return parts.index(PICTURE[case]) + 1


def check(case='old', parts=('heartwood', 'sapwood', 'cambium', 'bark')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'old', "parts": ('heartwood', 'sapwood', 'cambium', 'bark')}
VARIANTS = [{"case": c, "parts": ('cambium', 'heartwood', 'bark', 'sapwood')} for c in PICTURE if c != 'old']
ANSWER = solve(**PARAMS)
