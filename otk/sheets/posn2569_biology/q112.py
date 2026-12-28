"""Q112: crowded penguins defend their nests and end up evenly spaced, not at random, so ก is wrong."""

PICTURE = {
    'even': 'penguins',
    'random': 'dandelions',
    'herd': 'elephants',
    'water': 'stream_trees',
}
# population: (pattern, why)
FACTS = {
    'penguins': ('even', 'each guards its nest'),
    'elephants': ('clumped', 'live in herds'),
    'dandelions': ('random', 'seeds fall anywhere'),
    'stream_trees': ('clumped', 'need the water'),
}
WANTED = {
    'even': lambda f: f[0] == "even",
    'random': lambda f: f[0] == "random",
    'herd': lambda f: "herds" in f[1],
    'water': lambda f: "water" in f[1],
}


def solve(case='even', parts=('penguins', 'elephants', 'dandelions', 'stream_trees')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='even', parts=('penguins', 'elephants', 'dandelions', 'stream_trees')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'even', "parts": ('penguins', 'elephants', 'dandelions', 'stream_trees')}
VARIANTS = [{"case": c, "parts": ('dandelions', 'penguins', 'stream_trees', 'elephants')} for c in PICTURE if c != 'even']
ANSWER = solve(**PARAMS)
