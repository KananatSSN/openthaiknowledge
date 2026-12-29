"""Q70: hair cells for balance answer to bending, so they are mechanoreceptors (ง)."""

PICTURE = {
    'mechano': 'hair_cell',
    'chemo': 'taste_cell',
    'photo': 'rod_cell',
    'thermo': 'warm_ending',
}
# receptor: what it answers to
FACTS = {
    'hair_cell': 'bending',
    'taste_cell': 'molecules',
    'rod_cell': 'light',
    'warm_ending': 'heat',
}
WANTED = {
    'mechano': lambda f: f == "bending",
    'chemo': lambda f: f == "molecules",
    'photo': lambda f: f == "light",
    'thermo': lambda f: f == "heat",
}


def solve(case='mechano', parts=('hair_cell', 'taste_cell', 'rod_cell', 'warm_ending')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mechano', parts=('hair_cell', 'taste_cell', 'rod_cell', 'warm_ending')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'mechano', "parts": ('hair_cell', 'taste_cell', 'rod_cell', 'warm_ending')}
VARIANTS = [{"case": c, "parts": ('rod_cell', 'hair_cell', 'warm_ending', 'taste_cell')} for c in PICTURE if c != 'mechano']
ANSWER = solve(**PARAMS)
