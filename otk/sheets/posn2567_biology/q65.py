"""Q65: progesterone holds back the LH surge that lets an oocyte finish meiosis I and shed its polar body (ข)."""

PICTURE = {
    'blocks': 'progesterone',
    'surge': 'lh',
    'early': 'fsh',
    'follicle': 'estrogen',
}
# hormone: when it is highest
FACTS = {
    'lh': 'sharp peak just before release',
    'fsh': 'small rise in the first days',
    'estrogen': 'rises before release',
    'progesterone': 'high after release',
}
WANTED = {
    'blocks': lambda f: f == "high after release",
    'surge': lambda f: f.startswith("sharp"),
    'early': lambda f: "first days" in f,
    'follicle': lambda f: f == "rises before release",
}


def solve(case='blocks', parts=('lh', 'fsh', 'estrogen', 'progesterone')):
    return parts.index(PICTURE[case]) + 1


def check(case='blocks', parts=('lh', 'fsh', 'estrogen', 'progesterone')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'blocks', "parts": ('lh', 'fsh', 'estrogen', 'progesterone')}
VARIANTS = [{"case": c, "parts": ('estrogen', 'lh', 'progesterone', 'fsh')} for c in PICTURE if c != 'blocks']
ANSWER = solve(**PARAMS)
