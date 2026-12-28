"""Q41: a mature embryo sac has 7 cells and 8 nuclei, three of the cells antipodals (ข): one megaspore nucleus
divides by mitosis three times, and the central cell keeps two polar nuclei."""

PICTURE = {
    'mature': 'mature',
    'two mitoses': 'four_nuclei',
    'three mitoses, no walls': 'eight_nuclei',
    'after meiosis': 'one_megaspore',
}
# stage: (nuclei in the embryo sac, cells in it)
FACTS = {
    'one_megaspore': (1, 1),
    'four_nuclei': (4, 1),
    'eight_nuclei': (8, 1),
    'mature': (8, 7),
}
WANTED = {
    'mature': lambda f: f == (3 + 2 + 1 + 2, 3 + 2 + 1 + 1),
    'two mitoses': lambda f: f == (2 ** 2, 1),
    'three mitoses, no walls': lambda f: f == (2 ** 3, 1),
    'after meiosis': lambda f: f == (2 ** 0, 1),
}


def solve(case='mature', parts=('one_megaspore', 'four_nuclei', 'eight_nuclei', 'mature')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mature', parts=('one_megaspore', 'four_nuclei', 'eight_nuclei', 'mature')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'mature', "parts": ('one_megaspore', 'four_nuclei', 'eight_nuclei', 'mature')}
VARIANTS = [{"case": c, "parts": ('eight_nuclei', 'one_megaspore', 'mature', 'four_nuclei')} for c in PICTURE if c != 'mature']
ANSWER = solve(**PARAMS)
