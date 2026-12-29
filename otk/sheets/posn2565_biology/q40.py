"""Q40: a mycorrhiza is a fungus living together with a plant's root (ก)."""

PICTURE = {
    'root': 'mycorrhiza',
    'frog': 'chytrid',
    'club': 'mushroom',
    'sac': 'sac',
}
# picture: what it shows
FACTS = {
    'mycorrhiza': 'threads around a root',
    'chytrid': 'cases in the skin of a frog',
    'mushroom': 'four spores on a club',
    'sac': 'eight spores in a sac',
}
WANTED = {
    'root': lambda f: "root" in f,
    'frog': lambda f: "frog" in f,
    'club': lambda f: "club" in f,
    'sac': lambda f: "sac" in f,
}


def solve(case='root', parts=('mycorrhiza', 'chytrid', 'mushroom', 'sac')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='root', parts=('mycorrhiza', 'chytrid', 'mushroom', 'sac')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'root', "parts": ('mycorrhiza', 'chytrid', 'mushroom', 'sac')}
VARIANTS = [{"case": c, "parts": ('mushroom', 'mycorrhiza', 'sac', 'chytrid')} for c in PICTURE if c != 'root']
ANSWER = solve(**PARAMS)
