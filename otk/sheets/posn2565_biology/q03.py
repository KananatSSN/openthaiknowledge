"""Q3: yeast makes ethanol so that NAD+ is ready again for glycolysis (ข)."""

PICTURE = {
    'reuse': 'nad',
    'bubble': 'co2',
    'drink': 'ethanol',
    'power': 'atp',
}
# product: what becomes of it
FACTS = {
    'nad': 'goes back to glycolysis',
    'co2': 'gas that leaves',
    'ethanol': 'takes the electrons at the end',
    'atp': 'energy for the cell',
}
WANTED = {
    'reuse': lambda f: "back" in f,
    'bubble': lambda f: "gas" in f,
    'drink': lambda f: "electrons" in f,
    'power': lambda f: "energy" in f,
}


def solve(case='reuse', parts=('nad', 'co2', 'ethanol', 'atp')):
    return parts.index(PICTURE[case]) + 1


def check(case='reuse', parts=('nad', 'co2', 'ethanol', 'atp')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'reuse', "parts": ('nad', 'co2', 'ethanol', 'atp')}
VARIANTS = [{"case": c, "parts": ('ethanol', 'nad', 'atp', 'co2')} for c in PICTURE if c != 'reuse']
ANSWER = solve(**PARAMS)
