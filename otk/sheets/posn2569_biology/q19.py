"""Q19: which statement about prophase I is false? Crossing over is between non-sister chromatids of a
homologous pair, not between sisters (ง)."""

PICTURE = {
    'crossing over': 'non_sisters',
    'nothing new': 'sisters',
    'translocation': 'other_pair',
    'before': 'no_exchange',
}
# picture: (an exchange happened?, same pair of chromosomes?, does a chromatid gain other alleles?)
FACTS = {
    'non_sisters': (True, True, True),
    'sisters': (True, True, False),
    'other_pair': (True, False, True),
    'no_exchange': (False, True, False),
}
WANTED = {
    'crossing over': lambda f: f == (True, True, True),
    'nothing new': lambda f: f[0] and not f[2],
    'translocation': lambda f: not f[1],
    'before': lambda f: not f[0],
}


def solve(case='crossing over', parts=('non_sisters', 'sisters', 'other_pair', 'no_exchange')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='crossing over', parts=('non_sisters', 'sisters', 'other_pair', 'no_exchange')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'crossing over', "parts": ('non_sisters', 'sisters', 'other_pair', 'no_exchange')}
VARIANTS = [{"case": c, "parts": ('other_pair', 'non_sisters', 'no_exchange', 'sisters')} for c in PICTURE if c != 'crossing over']
ANSWER = solve(**PARAMS)
