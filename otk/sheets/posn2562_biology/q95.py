"""Q95: waves of squeezing in the gullet are mainly the work of smooth muscle (ก)."""

PICTURE = {
    'behind': 'behind',
    'ahead': 'ahead',
    'gate': 'gate',
    'store': 'store',
}
# spot: what happens there
FACTS = {
    'behind': 'ring muscle squeezes behind the food',
    'ahead': 'ring muscle rests ahead of the food',
    'gate': 'valve that lets food into the stomach',
    'store': 'bag that churns food with acid',
}
WANTED = {
    'behind': lambda f: "squeezes" in f,
    'ahead': lambda f: "rests" in f,
    'gate': lambda f: "valve" in f,
    'store': lambda f: "churns" in f,
}


def solve(case='behind', parts=('behind', 'ahead', 'gate', 'store')):
    return parts.index(PICTURE[case]) + 1


def check(case='behind', parts=('behind', 'ahead', 'gate', 'store')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Name the muscle from what the wall cells look like and how they obey."""
    wall = {"stripes": False, "at will": False}
    kinds = {"ก": {"stripes": False, "at will": False}, "ข": {"stripes": True, "at will": False},
             "ค": {"stripes": True, "at will": True}, "ง": {"stripes": True, "at will": True}}
    return [mark for mark, kind in kinds.items() if kind == wall]


PARAMS = {"case": 'behind', "parts": ('behind', 'ahead', 'gate', 'store')}
VARIANTS = [{"case": c, "parts": ('gate', 'behind', 'store', 'ahead')} for c in PICTURE if c != 'behind']
ANSWER = solve(**PARAMS)
