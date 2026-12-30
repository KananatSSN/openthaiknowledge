"""Q18: the diaphragm contracts and the ribs rise as we breathe in (ข)."""

PICTURE = {
    'pulled': 'pulled',
    'pushed': 'pushed',
    'leak': 'leak',
    'rest': 'rest',
}
# jar: (height of the rubber sheet, is there a hole)
FACTS = {
    'pulled': (-1, False),
    'pushed': (1, False),
    'rest': (0, False),
    'leak': (-1, True),
}
WANTED = {
    'pulled': lambda f: f == (-1, False),
    'pushed': lambda f: f[0] > 0,
    'leak': lambda f: f[1],
    'rest': lambda f: f[0] == 0,
}


def solve(case='pulled', parts=('pulled', 'pushed', 'rest', 'leak')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pulled', parts=('pulled', 'pushed', 'rest', 'leak')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Breathing in: muscles pull, the chest grows, its pressure falls (Boyle)."""
    height, _ = FACTS["pulled"]
    pressure = 1 / (1 - 0.2 * height) - 1                   # change when the jar's volume changes
    diaphragm, ribs = "contracts", "up"
    claims = {"ก": diaphragm == "relaxes", "ข": diaphragm == "contracts" and ribs == "up", "ค": pressure > 0, "ง": ribs == "down"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'pulled', "parts": ('pulled', 'pushed', 'rest', 'leak')}
VARIANTS = [{"case": c, "parts": ('rest', 'pulled', 'leak', 'pushed')} for c in PICTURE if c != 'pulled']
ANSWER = solve(**PARAMS)
