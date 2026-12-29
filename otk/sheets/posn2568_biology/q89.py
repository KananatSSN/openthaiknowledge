"""Q89: deuterostomes have three embryonic tissue layers (ค)."""

PICTURE = {
    'anus_first': 'deuterostome',
    'mouth_first': 'protostome',
    'pair': 'two_layers',
    'ball': 'no_gut',
}
# embryo: (cell layers, what the first opening becomes)
FACTS = {
    'protostome': (3, 'mouth'),
    'deuterostome': (3, 'anus'),
    'two_layers': (2, 'only opening'),
    'no_gut': (1, 'none'),
}
WANTED = {
    'anus_first': lambda f: f[1] == "anus",
    'mouth_first': lambda f: f == (3, "mouth"),
    'pair': lambda f: f[0] == 2,
    'ball': lambda f: f[0] == 1,
}


def solve(case='anus_first', parts=('protostome', 'deuterostome', 'two_layers', 'no_gut')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='anus_first', parts=('protostome', 'deuterostome', 'two_layers', 'no_gut')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'anus_first', "parts": ('protostome', 'deuterostome', 'two_layers', 'no_gut')}
VARIANTS = [{"case": c, "parts": ('two_layers', 'protostome', 'no_gut', 'deuterostome')} for c in PICTURE if c != 'anus_first']
ANSWER = solve(**PARAMS)
