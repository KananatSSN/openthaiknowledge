"""Q5: pyruvate is not turned into acetyl CoA when oxygen runs out (ง)."""

PICTURE = {
    'stops': 'enter',
    'spends': 'prime',
    'pays': 'pay',
    'nadh': 'oxidise',
}
# step: (place, still running?, what it does with ATP, does it make NADH?)
FACTS = {
    'prime': ('cytosol', True, 'spends', False),
    'oxidise': ('cytosol', True, 'none', True),
    'pay': ('cytosol', True, 'makes', False),
    'enter': ('mitochondrion', False, 'none', True),
}
WANTED = {
    'stops': lambda f: not f[1],
    'spends': lambda f: f[2] == "spends",
    'pays': lambda f: f[2] == "makes",
    'nadh': lambda f: f[1] and f[3],
}


def solve(case='stops', parts=('prime', 'oxidise', 'pay', 'enter')):
    return parts.index(PICTURE[case]) + 1


def check(case='stops', parts=('prime', 'oxidise', 'pay', 'enter')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The step least likely without oxygen."""
    options = {"ก": "prime", "ข": "oxidise", "ค": "pay", "ง": "enter"}
    return [mark for mark, step in options.items() if FACTS[step][0] == "mitochondrion"]


PARAMS = {"case": 'stops', "parts": ('prime', 'oxidise', 'pay', 'enter')}
VARIANTS = [{"case": c, "parts": ('pay', 'prime', 'enter', 'oxidise')} for c in PICTURE if c != 'stops']
ANSWER = solve(**PARAMS)
