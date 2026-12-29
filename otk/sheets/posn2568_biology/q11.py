"""Q11: receptors pick out their own ligand, so receptor-mediated endocytosis is more specific than pinocytosis (ค); both use ATP."""

PICTURE = {
    'chosen': 'receptor',
    'fluid': 'pinocytosis',
    'big': 'phagocytosis',
    'out': 'exocytosis',
}
# way: (direction, what is carried)
FACTS = {
    'phagocytosis': ('in', 'particle'),
    'pinocytosis': ('in', 'fluid'),
    'receptor': ('in', 'bound'),
    'exocytosis': ('out', 'made'),
}
WANTED = {
    'chosen': lambda f: f[1] == "bound",
    'fluid': lambda f: f[1] == "fluid",
    'big': lambda f: f[1] == "particle",
    'out': lambda f: f[0] == "out",
}


def solve(case='chosen', parts=('phagocytosis', 'pinocytosis', 'receptor', 'exocytosis')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='chosen', parts=('phagocytosis', 'pinocytosis', 'receptor', 'exocytosis')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'chosen', "parts": ('phagocytosis', 'pinocytosis', 'receptor', 'exocytosis')}
VARIANTS = [{"case": c, "parts": ('receptor', 'phagocytosis', 'exocytosis', 'pinocytosis')} for c in PICTURE if c != 'chosen']
ANSWER = solve(**PARAMS)
