"""Q94: ACTH and TSH are released when hormones of the hypothalamus call for them (ก)."""

PICTURE = {
    'chain': 'hormone',
    'sugar': 'blood',
    'fright': 'nerve',
    'night': 'dark',
}
# picture: what makes the gland release its hormone
FACTS = {
    'hormone': 'another hormone',
    'blood': 'a substance in the blood',
    'nerve': 'a nerve',
    'dark': 'darkness seen by the eyes',
}
WANTED = {
    'chain': lambda f: "hormone" in f,
    'sugar': lambda f: "blood" in f,
    'fright': lambda f: f == "a nerve",
    'night': lambda f: "darkness" in f,
}


def solve(case='chain', parts=('hormone', 'blood', 'nerve', 'dark')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='chain', parts=('hormone', 'blood', 'nerve', 'dark')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'chain', "parts": ('hormone', 'blood', 'nerve', 'dark')}
VARIANTS = [{"case": c, "parts": ('nerve', 'hormone', 'dark', 'blood')} for c in PICTURE if c != 'chain']
ANSWER = solve(**PARAMS)
