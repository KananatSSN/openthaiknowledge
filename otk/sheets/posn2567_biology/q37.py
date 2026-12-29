"""Q37: hair cells of the inner ear answer to bending: mechanoreceptors (ก)."""

PICTURE = {
    'hearing': 'hair_cell',
    'pain': 'free_ending',
    'chemical': 'taste_cell',
    'light': 'rod',
}
# receptor: what sets it off
FACTS = {
    'hair_cell': 'bending',
    'free_ending': 'injury',
    'taste_cell': 'molecules',
    'rod': 'light',
}
WANTED = {
    'hearing': lambda f: f == "bending",
    'pain': lambda f: f == "injury",
    'chemical': lambda f: f == "molecules",
    'light': lambda f: f == "light",
}


def solve(case='hearing', parts=('hair_cell', 'free_ending', 'taste_cell', 'rod')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hearing', parts=('hair_cell', 'free_ending', 'taste_cell', 'rod')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'hearing', "parts": ('hair_cell', 'free_ending', 'taste_cell', 'rod')}
VARIANTS = [{"case": c, "parts": ('taste_cell', 'hair_cell', 'rod', 'free_ending')} for c in PICTURE if c != 'hearing']
ANSWER = solve(**PARAMS)
