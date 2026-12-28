"""Q92: parathyroid hormone raises, not lowers, the uptake of calcium from food, through vitamin D (ค)."""

PICTURE = {
    'from food': 'intestine',
    'bone': 'osteoclast',
    'kidney': 'tubule',
    'gland': 'parathyroid',
}
# part: what it does when calcium is low
FACTS = {
    'parathyroid': 'releases the hormone',
    'osteoclast': 'breaks down bone',
    'tubule': 'takes calcium back from urine',
    'intestine': 'takes more calcium from food',
}
WANTED = {
    'from food': lambda f: "food" in f,
    'bone': lambda f: "bone" in f,
    'kidney': lambda f: "urine" in f,
    'gland': lambda f: "hormone" in f,
}


def solve(case='from food', parts=('parathyroid', 'osteoclast', 'tubule', 'intestine')):
    return parts.index(PICTURE[case]) + 1


def check(case='from food', parts=('parathyroid', 'osteoclast', 'tubule', 'intestine')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'from food', "parts": ('parathyroid', 'osteoclast', 'tubule', 'intestine')}
VARIANTS = [{"case": c, "parts": ('tubule', 'parathyroid', 'intestine', 'osteoclast')} for c in PICTURE if c != 'from food']
ANSWER = solve(**PARAMS)
