"""Q105: E is a spore, a single cell made by meiosis; pollen is a small male gametophyte, so ก is the wrong statement. The
capsule C is the 2n sporophyte, as a fern plant is, and the flat thallus F is the main stage."""

PICTURE = {
    'spore': 'spore',
    '2n': 'capsule',
    'main': 'thallus',
    'stalk': 'umbrella',
}
# part: (sets of chromosomes, what it is)
FACTS = {
    'thallus': (1, 'main plant'),
    'umbrella': (1, 'stalk that bears the egg organs'),
    'capsule': (2, 'sporophyte'),
    'spore': (1, 'single cell made by meiosis'),
}
WANTED = {
    'spore': lambda f: "meiosis" in f[1],
    '2n': lambda f: f[0] == 2,
    'main': lambda f: "main" in f[1],
    'stalk': lambda f: "egg" in f[1],
}


def solve(case='spore', parts=('thallus', 'umbrella', 'capsule', 'spore')):
    return parts.index(PICTURE[case]) + 1


def check(case='spore', parts=('thallus', 'umbrella', 'capsule', 'spore')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'spore', "parts": ('thallus', 'umbrella', 'capsule', 'spore')}
VARIANTS = [{"case": c, "parts": ('capsule', 'thallus', 'spore', 'umbrella')} for c in PICTURE if c != 'spore']
ANSWER = solve(**PARAMS)
