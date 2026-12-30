"""Q80: an ascospore comes from meiosis, so it holds a free mix of the parents' chromosomes (ก)."""

from itertools import product

PICTURE = {
    'mixed': 'mixed',
    'alike': 'alike',
    'body': 'body',
    'faulty': 'faulty',
}
# cell: (parents' colours of its long chromosomes, of its short ones)
FACTS = {
    'body': ('mp', 'mp'),
    'mixed': ('m', 'p'),
    'alike': ('m', 'm'),
    'faulty': ('mp', 'p'),
}
WANTED = {
    'mixed': lambda f: all(len(k) == 1 for k in f) and f[0] != f[1],
    'alike': lambda f: all(len(k) == 1 for k in f) and f[0] == f[1],
    'body': lambda f: all(len(k) == 2 for k in f),
    'faulty': lambda f: len(f[0]) != len(f[1]),
}


def solve(case='mixed', parts=('body', 'mixed', 'alike', 'faulty')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mixed', parts=('body', 'mixed', 'alike', 'faulty')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def gametes():
    """Every way two pairs can part, one from each pair."""
    return set(product("mp", repeat=2))


def paper():
    """Only a cell made by meiosis carries a fresh free mix."""
    made_by = {"ก": "meiosis", "ข": "mitosis", "ค": "fusion", "ง": "mitosis"}     # ascospore, shoot tip, zygote, pollen mother cell
    assert {FACTS["mixed"], FACTS["alike"]} <= gametes() and FACTS["faulty"] not in gametes()
    return [mark for mark, way in made_by.items() if way == "meiosis"]


PARAMS = {"case": 'mixed', "parts": ('body', 'mixed', 'alike', 'faulty')}
VARIANTS = [{"case": c, "parts": ('alike', 'body', 'faulty', 'mixed')} for c in PICTURE if c != 'mixed']
ANSWER = solve(**PARAMS)
