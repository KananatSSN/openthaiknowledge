"""Q5: lanes 3 and 4 hold a nucleoplasm protein and a histone, so both come from the nucleus (ค)."""

PICTURE = {
    'nucleus': 'dna',
    'membrane': 'membrane',
    'fluid': 'cytosol',
    'frame': 'skeleton',
}
# lane: bands of (cytosol, membrane, DNA, cytoskeleton) proteins
FACTS = {
    'cytosol': (1.0, 0.25, 0.0, 0.0),
    'membrane': (0.2, 1.0, 0.0, 0.0),
    'dna': (0.0, 0.0, 1.0, 0.0),
    'skeleton': (0.0, 0.0, 0.0, 1.0),
}
WANTED = {
    'nucleus': lambda f: f.index(max(f)) == 2,
    'membrane': lambda f: f.index(max(f)) == 1,
    'fluid': lambda f: f.index(max(f)) == 0,
    'frame': lambda f: f.index(max(f)) == 3,
}


def solve(case='nucleus', parts=('cytosol', 'membrane', 'dna', 'skeleton')):
    return parts.index(PICTURE[case]) + 1


def check(case='nucleus', parts=('cytosol', 'membrane', 'dna', 'skeleton')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Name each of the paper's five lanes by its strongest protein."""
    lanes = {1: "cytoplasm", 2: "membrane", 3: "nucleoplasm", 4: "DNA", 5: "cytoskeleton"}
    claims = {"ก": lanes[1] == "membrane", "ข": lanes[2] == "cytoplasm", "ค": {lanes[3], lanes[4]} == {"nucleoplasm", "DNA"}, "ง": lanes[5] == "membrane"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'nucleus', "parts": ('cytosol', 'membrane', 'dna', 'skeleton')}
VARIANTS = [{"case": c, "parts": ('dna', 'cytosol', 'skeleton', 'membrane')} for c in PICTURE if c != 'nucleus']
ANSWER = solve(**PARAMS)
