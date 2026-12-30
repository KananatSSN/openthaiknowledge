"""Q32: white matter is myelinated axons inside the brain and spinal cord (ข)."""

PICTURE = {
    'white': 'white',
    'grey': 'grey',
    'ganglion': 'ganglion',
    'nerve': 'nerve',
}
# place: what is there
FACTS = {
    'white': 'wrapped axons inside the cord',
    'grey': 'cell bodies inside the cord',
    'ganglion': 'cell bodies of sensory nerves outside the cord',
    'nerve': 'axons outside the cord',
}
WANTED = {
    'white': lambda f: f.startswith("wrapped axons"),
    'grey': lambda f: f == "cell bodies inside the cord",
    'ganglion': lambda f: "sensory" in f,
    'nerve': lambda f: f == "axons outside the cord",
}


def solve(case='white', parts=('white', 'grey', 'ganglion', 'nerve')):
    return parts.index(PICTURE[case]) + 1


def check(case='white', parts=('white', 'grey', 'ganglion', 'nerve')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """White matter is named only inside the central nervous system."""
    where = {"central"} if FACTS["white"].endswith("inside the cord") else {"peripheral"}
    options = {"ก": {"somatic"}, "ข": {"central"}, "ค": {"peripheral"}, "ง": {"central", "peripheral"}}
    return [mark for mark, places in options.items() if places == where]


PARAMS = {"case": 'white', "parts": ('white', 'grey', 'ganglion', 'nerve')}
VARIANTS = [{"case": c, "parts": ('ganglion', 'white', 'nerve', 'grey')} for c in PICTURE if c != 'white']
ANSWER = solve(**PARAMS)
