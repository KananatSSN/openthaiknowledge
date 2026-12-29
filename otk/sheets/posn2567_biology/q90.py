"""Q90: a mutation in a skin cell is not passed on, so it leaves the gene pool alone (ข)."""

PICTURE = {
    'none': 'skin',
    'flow': 'leaving',
    'drift': 'chance',
    'mates': 'choosing',
}
# event: (allele frequencies change, how)
FACTS = {
    'leaving': (True, 'moves'),
    'chance': (True, 'dies by chance'),
    'choosing': (True, 'chosen as mates'),
    'skin': (False, 'skin cell mutates'),
}
WANTED = {
    'none': lambda f: not f[0],
    'flow': lambda f: f[1] == "moves",
    'drift': lambda f: "chance" in f[1],
    'mates': lambda f: "mates" in f[1],
}


def solve(case='none', parts=('leaving', 'chance', 'choosing', 'skin')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='none', parts=('leaving', 'chance', 'choosing', 'skin')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'none', "parts": ('leaving', 'chance', 'choosing', 'skin')}
VARIANTS = [{"case": c, "parts": ('choosing', 'leaving', 'skin', 'chance')} for c in PICTURE if c != 'none']
ANSWER = solve(**PARAMS)
