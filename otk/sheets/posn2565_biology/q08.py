"""Q8: a coil held by hydrogen bonds along a backbone with side groups is a polypeptide (ข)."""

PICTURE = {
    'helix': 'protein',
    'tails': 'fat',
    'ladder': 'dna',
    'sugar': 'starch',
}
# molecule: what it is built from
FACTS = {
    'protein': 'amino acids',
    'fat': 'fatty acids and glycerol',
    'dna': 'nucleotides',
    'starch': 'sugars',
}
WANTED = {
    'helix': lambda f: "amino" in f,
    'tails': lambda f: "fatty" in f,
    'ladder': lambda f: "nucleotides" in f,
    'sugar': lambda f: f == "sugars",
}


def solve(case='helix', parts=('protein', 'fat', 'dna', 'starch')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='helix', parts=('protein', 'fat', 'dna', 'starch')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'helix', "parts": ('protein', 'fat', 'dna', 'starch')}
VARIANTS = [{"case": c, "parts": ('dna', 'protein', 'starch', 'fat')} for c in PICTURE if c != 'helix']
ANSWER = solve(**PARAMS)
