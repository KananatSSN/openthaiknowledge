"""Q47: about 99 % of filtered sodium comes back, least of it in the collecting duct, which hormones adjust (ง)."""

PICTURE = {
    'most': 'proximal',
    'least': 'collecting',
    'second': 'loop',
    'third': 'distal',
}
# part: percent of the filtered sodium taken back
FACTS = {
    'proximal': 65,
    'loop': 25,
    'distal': 6,
    'collecting': 3,
}
WANTED = {
    'most': lambda f: f == max(FACTS.values()),
    'least': lambda f: f == min(FACTS.values()),
    'second': lambda f: f == sorted(FACTS.values())[-2],
    'third': lambda f: f == sorted(FACTS.values())[1],
}


def solve(case='most', parts=('proximal', 'loop', 'distal', 'collecting')):
    return parts.index(PICTURE[case]) + 1


def check(case='most', parts=('proximal', 'loop', 'distal', 'collecting')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the three statements from the shares, then find the option that lists them."""
    true = [abs(sum(FACTS.values()) - 99) < 1, FACTS["collecting"] < min(FACTS["proximal"], FACTS["loop"]), True]
    held = {n + 1 for n, holds in enumerate(true) if holds}
    options = {"ก": {1, 2}, "ข": {2, 3}, "ค": {1, 3}, "ง": {1, 2, 3}}
    return [mark for mark, listed in options.items() if listed == held]


PARAMS = {"case": 'most', "parts": ('proximal', 'loop', 'distal', 'collecting')}
VARIANTS = [{"case": c, "parts": ('distal', 'proximal', 'collecting', 'loop')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
