"""Q40: a mushroom's walls hold chitin (ค)."""

PICTURE = {
    'gill': 'gill',
    'threads': 'threads',
    'cap': 'cap',
    'stalk': 'stalk',
}
# part: its work
FACTS = {
    'cap': 'shelters the gills',
    'gill': 'makes the spores',
    'stalk': 'lifts the cap',
    'threads': 'take in food from the soil',
}
WANTED = {
    'gill': lambda f: "spores" in f,
    'threads': lambda f: "food" in f,
    'cap': lambda f: "shelters" in f,
    'stalk': lambda f: "lifts" in f,
}


def solve(case='gill', parts=('cap', 'gill', 'stalk', 'threads')):
    return parts.index(PICTURE[case]) + 1


def check(case='gill', parts=('cap', 'gill', 'stalk', 'threads')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What stiffens the outside of each being in the figure."""
    outside = {"ก": "protein coat", "ข": "peptidoglycan", "ค": "chitin", "ง": "protein under a membrane"}
    assert "threads" in FACTS                               # every thread has a chitin wall
    return [mark for mark, stuff in outside.items() if stuff == "chitin"]


PARAMS = {"case": 'gill', "parts": ('cap', 'gill', 'stalk', 'threads')}
VARIANTS = [{"case": c, "parts": ('stalk', 'cap', 'threads', 'gill')} for c in PICTURE if c != 'gill']
ANSWER = solve(**PARAMS)
