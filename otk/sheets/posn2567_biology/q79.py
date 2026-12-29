"""Q79: explaining care by the young that survive is an ultimate cause (ข)."""

PICTURE = {
    'ultimate': 'survival',
    'body': 'hormone',
    'practice': 'learning',
    'family': 'tree',
}
# picture: the kind of answer it gives
FACTS = {
    'hormone': 'how, now',
    'learning': 'how, over a life',
    'survival': 'why, by survival',
    'tree': 'why, by descent',
}
WANTED = {
    'ultimate': lambda f: "survival" in f,
    'body': lambda f: f == "how, now",
    'practice': lambda f: "over a life" in f,
    'family': lambda f: "descent" in f,
}


def solve(case='ultimate', parts=('hormone', 'learning', 'survival', 'tree')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ultimate', parts=('hormone', 'learning', 'survival', 'tree')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ultimate', "parts": ('hormone', 'learning', 'survival', 'tree')}
VARIANTS = [{"case": c, "parts": ('survival', 'hormone', 'tree', 'learning')} for c in PICTURE if c != 'ultimate']
ANSWER = solve(**PARAMS)
