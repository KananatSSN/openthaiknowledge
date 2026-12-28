"""Q83: C shares its latest ancestor with birds, so a crocodile fits (ค). A branches off before the bony fishes, as sharks
do, and B is an amphibian."""

PICTURE = {
    'crocodile': 'crocodile',
    'shark': 'shark',
    'frog': 'frog',
    'human': 'mammal',
}
# animal: new traits on its way from the root
FACTS = {
    'shark': ('jaws',),
    'frog': ('jaws', 'bone', 'limbs'),
    'crocodile': ('jaws', 'bone', 'limbs', 'amnion'),
    'mammal': ('jaws', 'bone', 'limbs', 'amnion', 'hair'),
}
WANTED = {
    'crocodile': lambda f: f[-1] == "amnion",
    'shark': lambda f: len(f) == 1,
    'frog': lambda f: f[-1] == "limbs",
    'human': lambda f: "hair" in f,
}


def solve(case='crocodile', parts=('shark', 'frog', 'crocodile', 'mammal')):
    return parts.index(PICTURE[case]) + 1


def check(case='crocodile', parts=('shark', 'frog', 'crocodile', 'mammal')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'crocodile', "parts": ('shark', 'frog', 'crocodile', 'mammal')}
VARIANTS = [{"case": c, "parts": ('crocodile', 'shark', 'mammal', 'frog')} for c in PICTURE if c != 'crocodile']
ANSWER = solve(**PARAMS)
