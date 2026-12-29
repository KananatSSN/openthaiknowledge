"""Q17: which process does fermentation keep going? Glycolysis (ก): it needs NAD+, and fermentation makes
NAD+ again from NADH without oxygen."""

PICTURE = {
    'kept going': 'glycolysis',
    'remakes NAD': 'nad_return',
    'stops first': 'electron_chain',
    'makes acetyl CoA': 'pyruvate_link',
}
# step: (change in NAD+, runs without oxygen?, uses oxygen itself?)
FACTS = {
    'glycolysis': (-1, True, False),
    'nad_return': (1, True, False),
    'pyruvate_link': (-1, False, False),
    'electron_chain': (1, False, True),
}
WANTED = {
    'kept going': lambda f: f[0] < 0 and f[1],
    'remakes NAD': lambda f: f[0] > 0 and f[1],
    'stops first': lambda f: f[2],
    'makes acetyl CoA': lambda f: f[0] < 0 and not f[1],
}


def solve(case='kept going', parts=('glycolysis', 'nad_return', 'pyruvate_link', 'electron_chain')):
    return parts.index(PICTURE[case]) + 1


def check(case='kept going', parts=('glycolysis', 'nad_return', 'pyruvate_link', 'electron_chain')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'kept going', "parts": ('glycolysis', 'nad_return', 'pyruvate_link', 'electron_chain')}
VARIANTS = [{"case": c, "parts": ('pyruvate_link', 'glycolysis', 'electron_chain', 'nad_return')} for c in PICTURE if c != 'kept going']
ANSWER = solve(**PARAMS)
