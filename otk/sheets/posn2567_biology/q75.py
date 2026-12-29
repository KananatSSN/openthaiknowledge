"""Q75: desert plants evolved crassulacean acid metabolism (ค)."""

PICTURE = {
    'cam': 'cactus',
    'root': 'deep_root',
    'wait': 'seed',
    'wide': 'broad_leaf',
}
# plant: how it deals with water
FACTS = {
    'cactus': 'opens pores at night',
    'deep_root': 'reaches deep water',
    'seed': 'waits as seed',
    'broad_leaf': 'wide leaves in rain',
}
WANTED = {
    'cam': lambda f: "night" in f,
    'root': lambda f: "deep" in f,
    'wait': lambda f: "seed" in f,
    'wide': lambda f: "wide" in f,
}


def solve(case='cam', parts=('cactus', 'deep_root', 'seed', 'broad_leaf')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cam', parts=('cactus', 'deep_root', 'seed', 'broad_leaf')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cam', "parts": ('cactus', 'deep_root', 'seed', 'broad_leaf')}
VARIANTS = [{"case": c, "parts": ('seed', 'cactus', 'broad_leaf', 'deep_root')} for c in PICTURE if c != 'cam']
ANSWER = solve(**PARAMS)
