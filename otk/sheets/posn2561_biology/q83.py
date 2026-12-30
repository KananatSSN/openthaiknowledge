"""Q83: red, pink and white in 1:2:1 is incomplete dominance (ง)."""

from itertools import product


PICTURE = {
    'blend': 'blend',
    'both': 'both',
    'helpers': 'helpers',
    'blocker': 'blocker',
}
# cross: (looks with their numbers, how the trait passes on)
FACTS = {
    'blend': ((('red', 4), ('pink', 8), ('white', 4)), 'incomplete dominance'),
    'both': ((('red and white', 16),), 'codominance'),
    'helpers': ((('purple', 9), ('white', 7)), 'two genes needed together'),
    'blocker': ((('white', 13), ('blue', 3)), 'one gene hides another'),
}
WANTED = {
    'blend': lambda f: f[1].startswith("incomplete"),
    'both': lambda f: f[1] == "codominance",
    'helpers': lambda f: (f[0][0][1], f[0][-1][1]) == (9, 7),
    'blocker': lambda f: (f[0][0][1], f[0][-1][1]) == (13, 3),
}


def solve(case='blend', parts=('blend', 'both', 'helpers', 'blocker')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='blend', parts=('blend', 'both', 'helpers', 'blocker')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def tally(look):
    """Numbers of each look among the 16 young of AaBb with itself."""
    cells = list(product((1, 0), repeat=2))
    seen = [look(a + c, b + d) for (a, b), (c, d) in product(cells, cells)]
    return {name: seen.count(name) for name in seen}


def paper():
    """The cross that shows incomplete dominance."""
    assert tally(lambda a, b: ("white", "pink", "red")[a]) == dict(FACTS["blend"][0])
    assert tally(lambda a, b: "purple" if a and b else "white") == dict(FACTS["helpers"][0])
    assert tally(lambda a, b: "blue" if b and not a else "white") == dict(FACTS["blocker"][0])
    options = {"ก": "both", "ข": "blocker", "ค": "helpers", "ง": "blend"}
    return [mark for mark, cross in options.items() if FACTS[cross][1] == "incomplete dominance"]


PARAMS = {"case": 'blend', "parts": ('blend', 'both', 'helpers', 'blocker')}
VARIANTS = [{"case": c, "parts": ('helpers', 'blend', 'blocker', 'both')} for c in PICTURE if c != 'blend']
ANSWER = solve(**PARAMS)
