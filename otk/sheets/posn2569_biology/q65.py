"""Q65: without enterokinase no trypsin is made, and trypsin is what switches on the other zymogens (ข)."""

PICTURE = {
    'missing': 'enterokinase',
    'activator': 'trypsin',
    'inside': 'chymotrypsin',
    'end': 'carboxypeptidase',
}
# enzyme: (switched on by, what it does)
FACTS = {
    'enterokinase': (None, 'switches on trypsinogen'),
    'trypsin': ('enterokinase', 'switches on the other two'),
    'chymotrypsin': ('trypsin', 'cuts inside'),
    'carboxypeptidase': ('trypsin', 'cuts the end'),
}
WANTED = {
    'missing': lambda f: f[0] is None,
    'activator': lambda f: f[0] == "enterokinase",
    'inside': lambda f: f[1] == "cuts inside",
    'end': lambda f: f[1] == "cuts the end",
}


def solve(case='missing', parts=('enterokinase', 'trypsin', 'chymotrypsin', 'carboxypeptidase')):
    return parts.index(PICTURE[case]) + 1


def check(case='missing', parts=('enterokinase', 'trypsin', 'chymotrypsin', 'carboxypeptidase')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'missing', "parts": ('enterokinase', 'trypsin', 'chymotrypsin', 'carboxypeptidase')}
VARIANTS = [{"case": c, "parts": ('chymotrypsin', 'enterokinase', 'carboxypeptidase', 'trypsin')} for c in PICTURE if c != 'missing']
ANSWER = solve(**PARAMS)
