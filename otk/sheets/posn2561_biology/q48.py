"""Q48: echinoderms are the closest listed kin of backboned animals (ข)."""

PICTURE = {
    'kin': 'star',
    'moult': 'beetle',
    'shell': 'snail',
    'early': 'jelly',
}
# branch: (layers of cells in the embryo, first opening becomes, sheds its skin?)
FACTS = {
    'star': (3, 'anus', False),
    'beetle': (3, 'mouth', True),
    'snail': (3, 'mouth', False),
    'jelly': (2, 'mouth', False),
}
WANTED = {
    'kin': lambda f: f[1] == "anus",
    'moult': lambda f: f[2],
    'shell': lambda f: f == (3, "mouth", False),
    'early': lambda f: f[0] == 2,
}


def solve(case='kin', parts=('star', 'beetle', 'snail', 'jelly')):
    return parts.index(PICTURE[case]) + 1


def check(case='kin', parts=('star', 'beetle', 'snail', 'jelly')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The phylum closest to backboned animals, whose first opening becomes the anus."""
    options = {"ก": "mouth", "ข": FACTS["star"][1], "ค": FACTS["beetle"][1], "ง": FACTS["snail"][1]}  # annelids are mouth-first too
    return [mark for mark, opening in options.items() if opening == "anus"]


PARAMS = {"case": 'kin', "parts": ('star', 'beetle', 'snail', 'jelly')}
VARIANTS = [{"case": c, "parts": ('snail', 'star', 'jelly', 'beetle')} for c in PICTURE if c != 'kin']
ANSWER = solve(**PARAMS)
