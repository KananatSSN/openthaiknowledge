"""Q29: the ovary wall becomes the pericarp (ก)."""

PICTURE = {
    'fruit': 'wall',
    'coat': 'integument',
    'baby': 'egg',
    'food': 'central',
}
# part: what it becomes
FACTS = {
    'wall': 'fruit wall',
    'integument': 'seed coat',
    'egg': 'embryo',
    'central': 'endosperm',
}
WANTED = {
    'fruit': lambda f: f == "fruit wall",
    'coat': lambda f: f == "seed coat",
    'baby': lambda f: f == "embryo",
    'food': lambda f: f == "endosperm",
}


def solve(case='fruit', parts=('wall', 'integument', 'egg', 'central')):
    return parts.index(PICTURE[case]) + 1


def check(case='fruit', parts=('wall', 'integument', 'egg', 'central')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fruit', "parts": ('wall', 'integument', 'egg', 'central')}
VARIANTS = [{"case": c, "parts": ('egg', 'wall', 'central', 'integument')} for c in PICTURE if c != 'fruit']
ANSWER = solve(**PARAMS)
