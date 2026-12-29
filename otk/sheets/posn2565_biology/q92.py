"""Q92: founder and bottleneck effects are both random genetic drift (ข)."""

PICTURE = {
    'start': 'founder',
    'neck': 'bottleneck',
    'chosen': 'selection',
    'gene': 'flow',
}
# change: what happens
FACTS = {
    'founder': 'a few leave and start a new group',
    'bottleneck': 'a disaster leaves a few',
    'selection': 'birds take the ones that show',
    'flow': 'members move both ways',
}
WANTED = {
    'start': lambda f: "new group" in f,
    'neck': lambda f: "disaster" in f,
    'chosen': lambda f: "show" in f,
    'gene': lambda f: "both ways" in f,
}


def solve(case='start', parts=('founder', 'bottleneck', 'selection', 'flow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='start', parts=('founder', 'bottleneck', 'selection', 'flow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test each option on both effects: (needs a small group, by chance, selects, adds variation)."""
    both = {"founder": (True, True, False, False), "bottleneck": (True, True, False, False)}
    claims = {"ก": lambda e: not e[0], "ข": lambda e: e[1], "ค": lambda e: e[2], "ง": lambda e: e[3]}
    return [mark for mark, holds in claims.items() if all(holds(effect) for effect in both.values())]


PARAMS = {"case": 'start', "parts": ('founder', 'bottleneck', 'selection', 'flow')}
VARIANTS = [{"case": c, "parts": ('selection', 'founder', 'flow', 'bottleneck')} for c in PICTURE if c != 'start']
ANSWER = solve(**PARAMS)
