"""Q43: hydra also reproduces with eggs and sperm, so 'asexual only' is false (ข)."""

PICTURE = {
    'sexual': 'sexual',
    'bud': 'bud',
    'eating': 'eating',
    'emptying': 'emptying',
}
# hydra: what is going on
FACTS = {
    'bud': 'a copy grows from the side',
    'sexual': 'makes eggs and sperm',
    'eating': 'the mouth takes prey into the body space',
    'emptying': 'waste leaves by the mouth',
}
WANTED = {
    'sexual': lambda f: "sperm" in f,
    'bud': lambda f: "copy" in f,
    'eating': lambda f: "prey" in f,
    'emptying': lambda f: "waste" in f,
}


def solve(case='sexual', parts=('bud', 'sexual', 'eating', 'emptying')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sexual', parts=('bud', 'sexual', 'eating', 'emptying')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about hydra is false."""
    ways = {"budding"} | ({"sexual"} if "sperm" in FACTS["sexual"] else set())
    claims = {"ก": "body space" in FACTS["eating"], "ข": ways == {"budding"}, "ค": "by the mouth" in FACTS["emptying"], "ง": len(("ectoderm", "endoderm")) == 2}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'sexual', "parts": ('bud', 'sexual', 'eating', 'emptying')}
VARIANTS = [{"case": c, "parts": ('eating', 'bud', 'emptying', 'sexual')} for c in PICTURE if c != 'sexual']
ANSWER = solve(**PARAMS)
