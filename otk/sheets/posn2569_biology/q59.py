"""Q59: ethylene speeds ageing and leaf fall by breaking down cells at the leaf stalk (ค). Cytokinin delays ageing, auxin
holds side buds back, and gibberellin starts the breakdown of starch."""

PICTURE = {
    'ripens': 'ethylene',
    'tall': 'gibberellin',
    'tip cut': 'auxin',
    'stays green': 'cytokinin',
}
# hormone: (ageing, stem length, side buds)
FACTS = {
    'auxin': (0, 1, -1),
    'gibberellin': (0, 2, 0),
    'ethylene': (1, -1, 0),
    'cytokinin': (-1, 0, 1),
}
WANTED = {
    'ripens': lambda f: f[0] > 0,
    'tall': lambda f: f[1] == 2,
    'tip cut': lambda f: f[2] < 0,
    'stays green': lambda f: f[0] < 0,
}


def solve(case='ripens', parts=('auxin', 'gibberellin', 'ethylene', 'cytokinin')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ripens', parts=('auxin', 'gibberellin', 'ethylene', 'cytokinin')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ripens', "parts": ('auxin', 'gibberellin', 'ethylene', 'cytokinin')}
VARIANTS = [{"case": c, "parts": ('ethylene', 'auxin', 'cytokinin', 'gibberellin')} for c in PICTURE if c != 'ripens']
ANSWER = solve(**PARAMS)
