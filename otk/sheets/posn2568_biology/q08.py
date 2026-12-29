"""Q8: water's high heat capacity comes from the hydrogen bonds between its molecules (ง)."""

PICTURE = {
    'heat': 'hydrogen_bond',
    'within': 'covalent',
    'minus': 'oxygen',
    'plus': 'hydrogen',
}
# part: (kind, where it acts or its partial charge)
FACTS = {
    'covalent': ('bond', 'within'),
    'hydrogen_bond': ('bond', 'between'),
    'oxygen': ('atom', 'negative'),
    'hydrogen': ('atom', 'positive'),
}
WANTED = {
    'heat': lambda f: f == ("bond", "between"),
    'within': lambda f: f == ("bond", "within"),
    'minus': lambda f: f == ("atom", "negative"),
    'plus': lambda f: f == ("atom", "positive"),
}


def solve(case='heat', parts=('covalent', 'hydrogen_bond', 'oxygen', 'hydrogen')):
    return parts.index(PICTURE[case]) + 1


def check(case='heat', parts=('covalent', 'hydrogen_bond', 'oxygen', 'hydrogen')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'heat', "parts": ('covalent', 'hydrogen_bond', 'oxygen', 'hydrogen')}
VARIANTS = [{"case": c, "parts": ('oxygen', 'covalent', 'hydrogen', 'hydrogen_bond')} for c in PICTURE if c != 'heat']
ANSWER = solve(**PARAMS)
