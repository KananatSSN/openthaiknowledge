"""Q84: y is on the X chromosome, so its F2 does not follow Mendel's ratio (ก)."""

PICTURE = {
    'sex': 'sex_linked',
    'free': 'apart',
    'tight': 'close',
    'ends': 'far',
}
# pair: (chromosome, place) of each gene; the X is chromosome 1
FACTS = {
    'sex_linked': ((1, 33), (3, 71)),
    'apart': ((2, 67), (3, 26)),
    'close': ((2, 48), (2, 54)),
    'far': ((3, 1), (3, 100)),
}
WANTED = {
    'sex': lambda f: 1 in (f[0][0], f[1][0]),
    'free': lambda f: 1 not in (f[0][0], f[1][0]) and f[0][0] != f[1][0],
    'tight': lambda f: f[0][0] == f[1][0] and abs(f[0][1] - f[1][1]) < 10,
    'ends': lambda f: f[0][0] == f[1][0] and abs(f[0][1] - f[1][1]) > 50,
}


def solve(case='sex', parts=('sex_linked', 'apart', 'close', 'far')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sex', parts=('sex_linked', 'apart', 'close', 'far')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose genes are not on two different autosomes."""
    chromosome = {"y": 1, "Cy": 2, "Sp": 2, "se": 3, "e": 3, "sv": 4, "bt": 4, "pr": 2}
    options = {"ก": ("y", "Cy"), "ข": ("Sp", "se"), "ค": ("e", "sv"), "ง": ("bt", "pr")}
    return [mark for mark, (one, other) in options.items()
            if 1 in (chromosome[one], chromosome[other]) or chromosome[one] == chromosome[other]]


PARAMS = {"case": 'sex', "parts": ('sex_linked', 'apart', 'close', 'far')}
VARIANTS = [{"case": c, "parts": ('close', 'sex_linked', 'far', 'apart')} for c in PICTURE if c != 'sex']
ANSWER = solve(**PARAMS)
