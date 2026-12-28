"""Q11: what happens to a protein after translation? Carbohydrate may be added in the Golgi complex (ก).
Secreted and membrane proteins are made on the rough ER, and most mitochondrial proteins on free ribosomes."""

PICTURE = {
    'finished and packed': 'golgi',
    'membrane protein': 'rough_er',
    'mitochondrial protein': 'free_ribosome',
    'breaks proteins down': 'lysosome',
}
# place: (makes proteins?, the protein goes into the ER?, what it does to a protein)
FACTS = {
    'free_ribosome': (True, False, 'joins amino acids'),
    'rough_er': (True, True, 'joins amino acids'),
    'golgi': (False, True, 'trims sugars'),
    'lysosome': (False, True, 'digests'),
}
WANTED = {
    'finished and packed': lambda f: f[2] == "trims sugars",
    'membrane protein': lambda f: f[0] and f[1],
    'mitochondrial protein': lambda f: f[0] and not f[1],
    'breaks proteins down': lambda f: f[2] == "digests",
}


def solve(case='finished and packed', parts=('free_ribosome', 'rough_er', 'golgi', 'lysosome')):
    return parts.index(PICTURE[case]) + 1


def check(case='finished and packed', parts=('free_ribosome', 'rough_er', 'golgi', 'lysosome')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'finished and packed', "parts": ('free_ribosome', 'rough_er', 'golgi', 'lysosome')}
VARIANTS = [{"case": c, "parts": ('golgi', 'free_ribosome', 'lysosome', 'rough_er')} for c in PICTURE if c != 'finished and packed']
ANSWER = solve(**PARAMS)
