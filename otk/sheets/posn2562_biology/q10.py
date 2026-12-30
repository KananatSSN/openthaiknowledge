"""Q10: the drawn sugar-bearing lipid has two-sided liking for water and a beta sugar (ค)."""

PICTURE = {
    'sugary': 'sugary',
    'fat': 'fat',
    'phospho': 'phospho',
    'sterol': 'sterol',
}
# lipid: (fatty tails, what else is on it)
FACTS = {
    'fat': (3, 'nothing'),
    'phospho': (2, 'phosphate'),
    'sugary': (2, 'sugar'),
    'sterol': (0, 'four rings'),
}
WANTED = {
    'sugary': lambda f: f[1] == "sugar",
    'fat': lambda f: f[0] == 3,
    'phospho': lambda f: f[1] == "phosphate",
    'sterol': lambda f: "rings" in f[1],
}


def solve(case='sugary', parts=('fat', 'phospho', 'sugary', 'sterol')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sugary', parts=('fat', 'phospho', 'sugary', 'sterol')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Read the drawn molecule: two tails, one sugar joined on its upper side, no glycerol."""
    tails, head = FACTS["sugary"]
    true = {1: False,                                       # the nitrogen belongs to sphingosine, not an amino acid
            2: tails > 0 and head == "sugar", 3: (tails, head) == FACTS["fat"], 4: head == "sugar"}
    rows = {"ก": {1, 2}, "ข": {1, 3}, "ค": {2, 4}, "ง": {3, 4}}
    return [mark for mark, row in rows.items() if row == {n for n, holds in true.items() if holds}]


PARAMS = {"case": 'sugary', "parts": ('fat', 'phospho', 'sugary', 'sterol')}
VARIANTS = [{"case": c, "parts": ('sugary', 'fat', 'sterol', 'phospho')} for c in PICTURE if c != 'sugary']
ANSWER = solve(**PARAMS)
