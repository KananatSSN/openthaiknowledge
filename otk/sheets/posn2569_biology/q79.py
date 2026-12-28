"""Q79: ADH raises the uptake of water in the collecting duct, so urine becomes more concentrated (ง). Aldosterone mainly
acts on sodium in the distal tubule and collecting duct."""

PICTURE = {
    'water in': 'channel',
    'binds': 'receptor',
    'stores': 'vesicle',
    'blood': 'blood',
}
# part: (order after ADH arrives, what it does)
FACTS = {
    'receptor': (1, 'binds ADH'),
    'vesicle': (2, 'stores channels'),
    'channel': (3, 'lets water into the cell'),
    'blood': (4, 'takes the water away'),
}
WANTED = {
    'water in': lambda f: "lets water" in f[1],
    'binds': lambda f: "binds" in f[1],
    'stores': lambda f: "stores" in f[1],
    'blood': lambda f: "away" in f[1],
}


def solve(case='water in', parts=('receptor', 'vesicle', 'channel', 'blood')):
    return parts.index(PICTURE[case]) + 1


def check(case='water in', parts=('receptor', 'vesicle', 'channel', 'blood')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'water in', "parts": ('receptor', 'vesicle', 'channel', 'blood')}
VARIANTS = [{"case": c, "parts": ('channel', 'receptor', 'blood', 'vesicle')} for c in PICTURE if c != 'water in']
ANSWER = solve(**PARAMS)
