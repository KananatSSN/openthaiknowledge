"""Q8: ester bonds join fats, not a protein's folds (ง)."""

PICTURE = {
    'least': 'ester',
    'sulfur': 'disulfide',
    'dashes': 'hydrogen',
    'oily': 'hydrophobic',
}
# bond: (helps a protein fold, kind)
FACTS = {
    'ester': (False, 'covalent'),
    'hydrogen': (True, 'weak attraction'),
    'disulfide': (True, 'covalent'),
    'hydrophobic': (True, 'water pushed out'),
}
WANTED = {
    'least': lambda f: not f[0],
    'sulfur': lambda f: f == (True, "covalent"),
    'dashes': lambda f: f[1] == "weak attraction",
    'oily': lambda f: f[1] == "water pushed out",
}


def solve(case='least', parts=('ester', 'hydrogen', 'disulfide', 'hydrophobic')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='least', parts=('ester', 'hydrogen', 'disulfide', 'hydrophobic')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'least', "parts": ('ester', 'hydrogen', 'disulfide', 'hydrophobic')}
VARIANTS = [{"case": c, "parts": ('disulfide', 'ester', 'hydrophobic', 'hydrogen')} for c in PICTURE if c != 'least']
ANSWER = solve(**PARAMS)
