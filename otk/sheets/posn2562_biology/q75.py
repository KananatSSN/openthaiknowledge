"""Q75: animals with a type I curve look after their young for long (ง)."""

PICTURE = {
    'cared': 'cared',
    'scattered': 'scattered',
    'even': 'even',
    'stepped': 'stepped',
}
# kind: of ten young, how many live at four equal ages
FACTS = {
    'cared': (10, 10, 9, 8),
    'even': (10, 7, 5, 3),
    'scattered': (10, 2, 1, 1),
    'stepped': (10, 5, 5, 0),
}
WANTED = {
    'cared': lambda f: f[2] >= 8,
    'scattered': lambda f: f[1] <= 2,
    'even': lambda f: all(0.55 <= b / a <= 0.75 for a, b in zip(f, f[1:])),
    'stepped': lambda f: f[1] == f[2],
}


def solve(case='cared', parts=('cared', 'even', 'scattered', 'stepped')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cared', parts=('cared', 'even', 'scattered', 'stepped')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Few die young only where the young are looked after."""
    early_loss = {name: ages[0] - ages[1] for name, ages in FACTS.items()}
    kind = min(early_loss, key=early_loss.get)
    options = {"ก": "short life", "ข": "breeds once", "ค": "many young", "ง": "cared"}
    return [mark for mark, trait in options.items() if trait == kind]


PARAMS = {"case": 'cared', "parts": ('cared', 'even', 'scattered', 'stepped')}
VARIANTS = [{"case": c, "parts": ('scattered', 'cared', 'stepped', 'even')} for c in PICTURE if c != 'cared']
ANSWER = solve(**PARAMS)
