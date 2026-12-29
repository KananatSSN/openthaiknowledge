"""Q28: the peel of a mango grows from the ovary wall (ก)."""

PICTURE = {
    'wall': 'mango',
    'aril': 'longan',
    'base': 'strawberry',
    'store': 'coconut',
}
# fruit: where the part people eat came from
FACTS = {
    'mango': 'ovary wall',
    'longan': 'ovule stalk',
    'strawberry': 'receptacle',
    'coconut': 'endosperm',
}
WANTED = {
    'wall': lambda f: f == "ovary wall",
    'aril': lambda f: f == "ovule stalk",
    'base': lambda f: f == "receptacle",
    'store': lambda f: f == "endosperm",
}


def solve(case='wall', parts=('mango', 'longan', 'strawberry', 'coconut')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='wall', parts=('mango', 'longan', 'strawberry', 'coconut')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'wall', "parts": ('mango', 'longan', 'strawberry', 'coconut')}
VARIANTS = [{"case": c, "parts": ('strawberry', 'mango', 'coconut', 'longan')} for c in PICTURE if c != 'wall']
ANSWER = solve(**PARAMS)
