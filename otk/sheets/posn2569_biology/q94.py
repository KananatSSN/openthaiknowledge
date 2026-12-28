"""Q94: A is FSH, B is LH, C is oestrogen and D is progesterone. High oestrogen on days 12-13 sets off the LH surge (ก)."""

PICTURE = {
    'feedback': 'estrogen',
    'ovulation': 'lh',
    'luteum': 'progesterone',
    'early': 'fsh',
}
# hormone: (made by, main peak day)
FACTS = {
    'fsh': ('pituitary', 3),
    'lh': ('pituitary', 13),
    'estrogen': ('follicle', 12),
    'progesterone': ('corpus luteum', 21),
}
WANTED = {
    'feedback': lambda f: f[0] == "follicle",
    'ovulation': lambda f: f == ("pituitary", 13),
    'luteum': lambda f: "luteum" in f[0],
    'early': lambda f: f[1] < 7,
}


def solve(case='feedback', parts=('fsh', 'lh', 'estrogen', 'progesterone')):
    return parts.index(PICTURE[case]) + 1


def check(case='feedback', parts=('fsh', 'lh', 'estrogen', 'progesterone')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'feedback', "parts": ('fsh', 'lh', 'estrogen', 'progesterone')}
VARIANTS = [{"case": c, "parts": ('estrogen', 'fsh', 'progesterone', 'lh')} for c in PICTURE if c != 'feedback']
ANSWER = solve(**PARAMS)
