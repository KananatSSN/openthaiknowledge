"""Q21: adaptive immunity has a great variety of receptors; the other three describe innate defence or deny memory (ก)."""

PICTURE = {
    'variety': 'many_kinds',
    'again': 'memory',
    'eat': 'engulf',
    'wall': 'barrier',
}
# picture: what it shows
FACTS = {
    'many_kinds': 'each cell fits one antigen',
    'memory': 'second answer is faster and higher',
    'engulf': 'a macrophage eats anything',
    'barrier': 'skin keeps germs out',
}
WANTED = {
    'variety': lambda f: "one antigen" in f,
    'again': lambda f: "second" in f,
    'eat': lambda f: "macrophage" in f,
    'wall': lambda f: "skin" in f,
}


def solve(case='variety', parts=('many_kinds', 'memory', 'engulf', 'barrier')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='variety', parts=('many_kinds', 'memory', 'engulf', 'barrier')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'variety', "parts": ('many_kinds', 'memory', 'engulf', 'barrier')}
VARIANTS = [{"case": c, "parts": ('engulf', 'many_kinds', 'barrier', 'memory')} for c in PICTURE if c != 'variety']
ANSWER = solve(**PARAMS)
