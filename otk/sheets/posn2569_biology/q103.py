"""Q103: white-rot fungi, which digest lignin and leave pale cellulose, are basidiomycetes (ง)."""

PICTURE = {
    'white': 'white_rot',
    'brown': 'brown_rot',
    'both': 'both_gone',
    'sound': 'sound',
}
# wood: (lignin left, cellulose left), %
FACTS = {
    'sound': (100, 100),
    'white_rot': (15, 80),
    'brown_rot': (90, 12),
    'both_gone': (20, 18),
}
WANTED = {
    'white': lambda f: f[0] < 50 <= f[1],
    'brown': lambda f: f[1] < 50 <= f[0],
    'both': lambda f: max(f) < 50,
    'sound': lambda f: min(f) == 100,
}


def solve(case='white', parts=('sound', 'white_rot', 'brown_rot', 'both_gone')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='white', parts=('sound', 'white_rot', 'brown_rot', 'both_gone')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'white', "parts": ('sound', 'white_rot', 'brown_rot', 'both_gone')}
VARIANTS = [{"case": c, "parts": ('brown_rot', 'sound', 'both_gone', 'white_rot')} for c in PICTURE if c != 'white']
ANSWER = solve(**PARAMS)
