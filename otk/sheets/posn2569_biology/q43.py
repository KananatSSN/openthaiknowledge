"""Q43: a microspore divides by mitosis into a generative cell and a tube cell (ข). The mother cell divides by meiosis,
most pollen is shed with two cells, and the tube cell only grows."""

PICTURE = {
    'two cells of pollen': 'first_mitosis',
    'halves': 'meiosis',
    'two sperm': 'second_mitosis',
    'no division': 'tube_growth',
}
# step: (sets of chromosomes before, sets after, nuclei before, nuclei after), for one cell or one grain
FACTS = {
    'meiosis': (2, 1, 1, 4),
    'first_mitosis': (1, 1, 1, 2),
    'tube_growth': (1, 1, 2, 2),
    'second_mitosis': (1, 1, 2, 3),
}
WANTED = {
    'two cells of pollen': lambda f: f[2:] == (1, 2),
    'halves': lambda f: f[1] < f[0],
    'two sperm': lambda f: f[2:] == (2, 3),
    'no division': lambda f: f[2] == f[3],
}


def solve(case='two cells of pollen', parts=('meiosis', 'first_mitosis', 'tube_growth', 'second_mitosis')):
    return parts.index(PICTURE[case]) + 1


def check(case='two cells of pollen', parts=('meiosis', 'first_mitosis', 'tube_growth', 'second_mitosis')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'two cells of pollen', "parts": ('meiosis', 'first_mitosis', 'tube_growth', 'second_mitosis')}
VARIANTS = [{"case": c, "parts": ('tube_growth', 'meiosis', 'second_mitosis', 'first_mitosis')} for c in PICTURE if c != 'two cells of pollen']
ANSWER = solve(**PARAMS)
