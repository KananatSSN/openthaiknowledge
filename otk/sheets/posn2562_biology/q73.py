"""Q73: plankton plants abound in the sunlit open water, the limnetic zone (ค)."""

PICTURE = {
    'open': 'open',
    'shore': 'shore',
    'deep': 'deep',
    'bed': 'bed',
}
# zone: what marks it
FACTS = {
    'shore': 'rooted plants in shallow light',
    'open': 'sunlit open water full of plankton',
    'deep': 'dark water below the light',
    'bed': 'mud where dead matter gathers',
}
WANTED = {
    'open': lambda f: "plankton" in f,
    'shore': lambda f: "rooted" in f,
    'deep': lambda f: "dark" in f,
    'bed': lambda f: "mud" in f,
}


def solve(case='open', parts=('shore', 'open', 'deep', 'bed')):
    return parts.index(PICTURE[case]) + 1


def check(case='open', parts=('shore', 'open', 'deep', 'bed')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The zone crowded with drifting plants."""
    names = {"ก": "deep", "ข": "bed", "ค": "open", "ง": "shore"}
    return [mark for mark, zone in names.items() if "plankton" in FACTS[zone]]


PARAMS = {"case": 'open', "parts": ('shore', 'open', 'deep', 'bed')}
VARIANTS = [{"case": c, "parts": ('deep', 'shore', 'bed', 'open')} for c in PICTURE if c != 'open']
ANSWER = solve(**PARAMS)
