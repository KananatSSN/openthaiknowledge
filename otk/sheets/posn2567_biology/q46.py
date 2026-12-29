"""Q46: concentrated blood sets off osmoreceptors and more water is taken back: 1 and 3 (ค)."""

PICTURE = {
    'sense': 'sensor',
    'hormone': 'release',
    'duct': 'duct',
    'thirst': 'drink',
}
# place: what happens there
FACTS = {
    'sensor': 'senses',
    'release': 'lets out ADH',
    'duct': 'takes back water',
    'drink': 'takes in water',
}
WANTED = {
    'sense': lambda f: f == "senses",
    'hormone': lambda f: f == "lets out ADH",
    'duct': lambda f: f == "takes back water",
    'thirst': lambda f: f == "takes in water",
}


def solve(case='sense', parts=('sensor', 'release', 'duct', 'drink')):
    return parts.index(PICTURE[case]) + 1


def check(case='sense', parts=('sensor', 'release', 'duct', 'drink')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sense', "parts": ('sensor', 'release', 'duct', 'drink')}
VARIANTS = [{"case": c, "parts": ('duct', 'sensor', 'drink', 'release')} for c in PICTURE if c != 'sense']
ANSWER = solve(**PARAMS)
