"""Q28: lotus fruits sit in the receptacle and together make an aggregate fruit (ข)."""

PICTURE = {
    'group': 'lotus',
    'joined': 'pineapple',
    'pod': 'pea',
    'stone': 'mango',
}
# fruit: (flowers, ovaries in each flower, seeds in each small fruit)
FACTS = {
    'lotus': (1, 20, 1),
    'pineapple': (100, 1, 0),
    'pea': (1, 1, 6),
    'mango': (1, 1, 1),
}
WANTED = {
    'group': lambda f: f[0] == 1 and f[1] > 1,
    'joined': lambda f: f[0] > 1,
    'pod': lambda f: f[:2] == (1, 1) and f[2] > 1,
    'stone': lambda f: f == (1, 1, 1),
}


def solve(case='group', parts=('lotus', 'pineapple', 'pea', 'mango')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='group', parts=('lotus', 'pineapple', 'pea', 'mango')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which of the four statements on lotus are true, and the option that lists them."""
    flowers, ovaries, seeds = FACTS["lotus"]
    true = {n for n, holds in {1: flowers > 1, 2: True, 3: flowers == 1 and ovaries > 1, 4: seeds > 1}.items() if holds}
    return [mark for mark, said in {"ก": {1, 2}, "ข": {2, 3}, "ค": {3, 4}, "ง": {1, 4}}.items() if said == true]


PARAMS = {"case": 'group', "parts": ('lotus', 'pineapple', 'pea', 'mango')}
VARIANTS = [{"case": c, "parts": ('pea', 'lotus', 'mango', 'pineapple')} for c in PICTURE if c != 'group']
ANSWER = solve(**PARAMS)
