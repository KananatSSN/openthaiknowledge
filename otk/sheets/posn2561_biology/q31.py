"""Q31: vegetables rich in oxalate raise the risk of kidney stones (ค)."""

PICTURE = {
    'source': 'leaf',
    'gather': 'kidney',
    'stuck': 'ureter',
    'bind': 'gut',
}
# place: what happens there
FACTS = {
    'leaf': 'holds needles of calcium oxalate',
    'gut': 'takes oxalate in unless calcium binds it first',
    'kidney': 'crystals gather as water is taken back',
    'ureter': 'narrow pipe where a stone sticks and hurts',
}
WANTED = {
    'source': lambda f: "needles" in f,
    'gather': lambda f: "gather" in f,
    'stuck': lambda f: "sticks" in f,
    'bind': lambda f: "calcium binds" in f,
}


def solve(case='source', parts=('leaf', 'gut', 'kidney', 'ureter')):
    return parts.index(PICTURE[case]) + 1


def check(case='source', parts=('leaf', 'gut', 'kidney', 'ureter')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The substance in some vegetables that builds stones with calcium."""
    options = {"ก": "phosphate", "ข": "carbonate", "ค": "oxalate", "ง": "citrate"}
    return [mark for mark, name in options.items() if name in FACTS["leaf"]]


PARAMS = {"case": 'source', "parts": ('leaf', 'gut', 'kidney', 'ureter')}
VARIANTS = [{"case": c, "parts": ('kidney', 'leaf', 'ureter', 'gut')} for c in PICTURE if c != 'source']
ANSWER = solve(**PARAMS)
