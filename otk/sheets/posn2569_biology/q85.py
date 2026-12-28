"""Q85: the cochlea is in the inner ear (ง); malleus, incus and stapes are in the middle ear."""

PICTURE = {
    'receptor': 'hair_cell',
    'shakes': 'basilar',
    'lid': 'tectorial',
    'to the brain': 'nerve',
}
# part: what it does
FACTS = {
    'hair_cell': 'turns movement into a signal',
    'tectorial': 'bends the hairs',
    'basilar': 'shakes with the fluid',
    'nerve': 'carries the signal to the brain',
}
WANTED = {
    'receptor': lambda f: "turns" in f,
    'shakes': lambda f: "shakes" in f,
    'lid': lambda f: "bends" in f,
    'to the brain': lambda f: "brain" in f,
}


def solve(case='receptor', parts=('hair_cell', 'tectorial', 'basilar', 'nerve')):
    return parts.index(PICTURE[case]) + 1


def check(case='receptor', parts=('hair_cell', 'tectorial', 'basilar', 'nerve')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which of the four printed structures lies in the inner ear?"""
    place = {"malleus": "middle", "incus": "middle", "stapes": "middle", "cochlea": "inner"}
    return [option for option, name in zip("กขคง", place) if place[name] == "inner"]


PARAMS = {"case": 'receptor', "parts": ('hair_cell', 'tectorial', 'basilar', 'nerve')}
VARIANTS = [{"case": c, "parts": ('basilar', 'hair_cell', 'nerve', 'tectorial')} for c in PICTURE if c != 'receptor']
ANSWER = solve(**PARAMS)
