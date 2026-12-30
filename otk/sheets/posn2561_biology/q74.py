"""Q74: the air holds the least sulphur (ค)."""

PICTURE = {
    'least': 'sky',
    'most': 'mud',
    'dissolved': 'sea',
    'protein': 'life',
}
# store: (place, million tonnes of sulphur, rounded)
FACTS = {
    'mud': ('mud and rock under the sea', 8000000000),
    'sea': ('dissolved in sea water', 1300000000),
    'life': ('living things', 8000),
    'sky': ('air', 5),
}
WANTED = {
    'least': lambda f: f[1] < 100,
    'most': lambda f: f[1] > 5000000000,
    'dissolved': lambda f: "dissolved" in f[0],
    'protein': lambda f: "living" in f[0],
}


def solve(case='least', parts=('mud', 'sea', 'life', 'sky')):
    return parts.index(PICTURE[case]) + 1


def check(case='least', parts=('mud', 'sea', 'life', 'sky')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The smallest store of sulphur."""
    options = {"ก": "mud", "ข": "sea", "ค": "sky", "ง": "life"}
    return [min(options, key=lambda mark: FACTS[options[mark]][1])]


PARAMS = {"case": 'least', "parts": ('mud', 'sea', 'life', 'sky')}
VARIANTS = [{"case": c, "parts": ('life', 'mud', 'sky', 'sea')} for c in PICTURE if c != 'least']
ANSWER = solve(**PARAMS)
