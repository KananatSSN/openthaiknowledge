"""Q91: mycoplasma is the prokaryote with no cell wall (ง)."""

PICTURE = {
    'bare': 'mycoplasma',
    'thick': 'gram_positive',
    'double': 'gram_negative',
    'coat': 'archaeon',
}
# cell: (membranes, layers of peptidoglycan, protein coat)
FACTS = {
    'mycoplasma': (1, 0, False),
    'gram_positive': (1, 7, False),
    'gram_negative': (2, 2, False),
    'archaeon': (1, 0, True),
}
WANTED = {
    'bare': lambda f: f == (1, 0, False),
    'thick': lambda f: f[1] > 5,
    'double': lambda f: f[0] == 2,
    'coat': lambda f: f[2],
}


def solve(case='bare', parts=('mycoplasma', 'gram_positive', 'gram_negative', 'archaeon')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bare', parts=('mycoplasma', 'gram_positive', 'gram_negative', 'archaeon')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'bare', "parts": ('mycoplasma', 'gram_positive', 'gram_negative', 'archaeon')}
VARIANTS = [{"case": c, "parts": ('gram_negative', 'mycoplasma', 'archaeon', 'gram_positive')} for c in PICTURE if c != 'bare']
ANSWER = solve(**PARAMS)
