"""Q15: a cell with ER and mitochondria is eukaryotic; one with only ribosomes and free DNA is prokaryotic (ก)."""

PICTURE = {
    'free_dna': 'bacterium',
    'no_wall': 'animal',
    'green': 'plant',
    'bud': 'yeast',
}
# cell: (nucleus, chloroplasts, cell wall)
FACTS = {
    'bacterium': (False, False, True),
    'animal': (True, False, False),
    'plant': (True, True, True),
    'yeast': (True, False, True),
}
WANTED = {
    'free_dna': lambda f: not f[0],
    'no_wall': lambda f: not f[2],
    'green': lambda f: f[1],
    'bud': lambda f: f == (True, False, True),
}


def solve(case='free_dna', parts=('bacterium', 'animal', 'plant', 'yeast')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='free_dna', parts=('bacterium', 'animal', 'plant', 'yeast')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'free_dna', "parts": ('bacterium', 'animal', 'plant', 'yeast')}
VARIANTS = [{"case": c, "parts": ('plant', 'bacterium', 'yeast', 'animal')} for c in PICTURE if c != 'free_dna']
ANSWER = solve(**PARAMS)
