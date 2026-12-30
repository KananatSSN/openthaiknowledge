"""Q37: hair cells in the ampulla feel movement, not chemicals (ก is false)."""

PICTURE = {
    'ampulla': 'ampulla',
    'otolith': 'otolith',
    'cochlea': 'cochlea',
    'nerve': 'nerve',
}
# part: its work
FACTS = {
    'ampulla': 'feels the head turning',
    'otolith': 'feels the head tilting',
    'cochlea': 'hears sound',
    'nerve': 'carries signals to the brain',
}
WANTED = {
    'ampulla': lambda f: "turning" in f,
    'otolith': lambda f: "tilting" in f,
    'cochlea': lambda f: "sound" in f,
    'nerve': lambda f: "brain" in f,
}


def solve(case='ampulla', parts=('ampulla', 'otolith', 'cochlea', 'nerve')):
    return parts.index(PICTURE[case]) + 1


def check(case='ampulla', parts=('ampulla', 'otolith', 'cochlea', 'nerve')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Hair cells are bent by moving fluid."""
    moved_by = "movement" if "turning" in FACTS["ampulla"] else "chemicals"
    claims = {"ก": moved_by == "chemicals", "ข": "turning" in FACTS["ampulla"], "ค": "sound" in FACTS["cochlea"], "ง": "brain" in FACTS["nerve"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'ampulla', "parts": ('ampulla', 'otolith', 'cochlea', 'nerve')}
VARIANTS = [{"case": c, "parts": ('cochlea', 'ampulla', 'nerve', 'otolith')} for c in PICTURE if c != 'ampulla']
ANSWER = solve(**PARAMS)
