"""Q36: a torn eardrum first weakens the shaking passed to the ear bones (ข)."""

PICTURE = {
    'next': 'bones',
    'torn': 'drum',
    'hair': 'cochlea',
    'turn': 'canals',
}
# part: its work
FACTS = {
    'drum': 'shaken by sound in the air',
    'bones': 'pass the shaking on',
    'cochlea': 'hair cells make the signal',
    'canals': 'sense turning, not sound',
}
WANTED = {
    'next': lambda f: "pass" in f,
    'torn': lambda f: "in the air" in f,
    'hair': lambda f: "signal" in f,
    'turn': lambda f: "turning" in f,
}


def solve(case='next', parts=('drum', 'bones', 'cochlea', 'canals')):
    return parts.index(PICTURE[case]) + 1


def check(case='next', parts=('drum', 'bones', 'cochlea', 'canals')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose part comes straight after the eardrum on the path of sound."""
    path = ["drum", "bones", "cochlea", "nerve"]
    options = {"ก": "cochlea", "ข": "bones", "ค": "canals", "ง": "nerve"}
    return [mark for mark, part in options.items() if part in path and path.index(part) == path.index("drum") + 1]


PARAMS = {"case": 'next', "parts": ('drum', 'bones', 'cochlea', 'canals')}
VARIANTS = [{"case": c, "parts": ('cochlea', 'drum', 'canals', 'bones')} for c in PICTURE if c != 'next']
ANSWER = solve(**PARAMS)
