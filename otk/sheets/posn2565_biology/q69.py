"""Q69: the lens of the eye grows from ectoderm (ค)."""

PICTURE = {
    'lens': 'skin',
    'brain': 'tube',
    'muscle': 'middle',
    'lining': 'gut',
}
# part: its name
FACTS = {
    'skin': 'ectoderm',
    'tube': 'neural tube',
    'middle': 'mesoderm',
    'gut': 'endoderm',
}
WANTED = {
    'lens': lambda f: f == "ectoderm",
    'brain': lambda f: "neural" in f,
    'muscle': lambda f: f == "mesoderm",
    'lining': lambda f: f == "endoderm",
}


def solve(case='lens', parts=('skin', 'tube', 'middle', 'gut')):
    return parts.index(PICTURE[case]) + 1


def check(case='lens', parts=('skin', 'tube', 'middle', 'gut')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'lens', "parts": ('skin', 'tube', 'middle', 'gut')}
VARIANTS = [{"case": c, "parts": ('middle', 'skin', 'gut', 'tube')} for c in PICTURE if c != 'lens']
ANSWER = solve(**PARAMS)
