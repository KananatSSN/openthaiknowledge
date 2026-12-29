"""Q17: chemical digestion is hydrolysis (ข)."""

PICTURE = {
    'digest': 'hydrolysis',
    'build': 'condensation',
    'burn': 'combustion',
    'redox': 'transfer',
}
# reaction: what happens
FACTS = {
    'hydrolysis': 'water goes in, a bond breaks',
    'condensation': 'a bond forms, water comes out',
    'combustion': 'oxygen and flame',
    'transfer': 'electrons change hands',
}
WANTED = {
    'digest': lambda f: "goes in" in f,
    'build': lambda f: "comes out" in f,
    'burn': lambda f: "flame" in f,
    'redox': lambda f: "electrons" in f,
}


def solve(case='digest', parts=('hydrolysis', 'condensation', 'combustion', 'transfer')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='digest', parts=('hydrolysis', 'condensation', 'combustion', 'transfer')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'digest', "parts": ('hydrolysis', 'condensation', 'combustion', 'transfer')}
VARIANTS = [{"case": c, "parts": ('combustion', 'hydrolysis', 'transfer', 'condensation')} for c in PICTURE if c != 'digest']
ANSWER = solve(**PARAMS)
