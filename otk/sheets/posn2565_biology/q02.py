"""Q2: the receptor that takes in signals is a glycoprotein (ง)."""

PICTURE = {
    'receptor': 'glycoprotein',
    'sheet': 'phospholipid',
    'steady': 'cholesterol',
    'hole': 'channel',
}
# molecule: what it is
FACTS = {
    'phospholipid': 'makes the double layer',
    'glycoprotein': 'protein with a sugar chain',
    'cholesterol': 'rings between the tails',
    'channel': 'protein with a hole',
}
WANTED = {
    'receptor': lambda f: "sugar" in f,
    'sheet': lambda f: "double" in f,
    'steady': lambda f: "rings" in f,
    'hole': lambda f: "hole" in f,
}


def solve(case='receptor', parts=('phospholipid', 'glycoprotein', 'cholesterol', 'channel')):
    return parts.index(PICTURE[case]) + 1


def check(case='receptor', parts=('phospholipid', 'glycoprotein', 'cholesterol', 'channel')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'receptor', "parts": ('phospholipid', 'glycoprotein', 'cholesterol', 'channel')}
VARIANTS = [{"case": c, "parts": ('cholesterol', 'phospholipid', 'channel', 'glycoprotein')} for c in PICTURE if c != 'receptor']
ANSWER = solve(**PARAMS)
