"""Q81: a bird's egg divides only in a small disc, not all the way through (ค is wrong)."""

PICTURE = {
    'disc': 'bird',
    'even': 'sea_urchin',
    'uneven': 'frog',
    'edge': 'insect',
}
# egg: (whole egg divides, where the dividing part lies)
FACTS = {
    'bird': (False, 'disc on top'),
    'frog': (True, 'unequal cells'),
    'sea_urchin': (True, 'equal cells'),
    'insect': (False, 'round the edge'),
}
WANTED = {
    'disc': lambda f: f[1] == "disc on top",
    'even': lambda f: f[1] == "equal cells",
    'uneven': lambda f: f[1] == "unequal cells",
    'edge': lambda f: f[1] == "round the edge",
}


def solve(case='disc', parts=('bird', 'frog', 'sea_urchin', 'insect')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='disc', parts=('bird', 'frog', 'sea_urchin', 'insect')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'disc', "parts": ('bird', 'frog', 'sea_urchin', 'insect')}
VARIANTS = [{"case": c, "parts": ('sea_urchin', 'bird', 'insect', 'frog')} for c in PICTURE if c != 'disc']
ANSWER = solve(**PARAMS)
