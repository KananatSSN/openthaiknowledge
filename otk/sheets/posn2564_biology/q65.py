"""Q65: hCG from the embryo keeps the corpus luteum from breaking down (ข)."""

PICTURE = {
    'hcg': 'hcg',
    'fsh': 'fsh',
    'estrogen': 'estrogen',
    'lh': 'lh',
}
# hormone: what it does
FACTS = {
    'hcg': 'the embryo keeps the yellow body alive',
    'fsh': 'the pituitary makes a follicle grow',
    'estrogen': 'the follicle makes the womb lining grow',
    'lh': 'a surge from the pituitary frees the egg',
}
WANTED = {
    'hcg': lambda f: "embryo" in f,
    'fsh': lambda f: "follicle grow" in f,
    'estrogen': lambda f: "lining" in f,
    'lh': lambda f: "frees the egg" in f,
}


def solve(case='hcg', parts=('hcg', 'fsh', 'estrogen', 'lh')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hcg', parts=('hcg', 'fsh', 'estrogen', 'lh')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The hormone that keeps the yellow body going in pregnancy."""
    keeper = next(name for name, work in FACTS.items() if "yellow body" in work)
    return [mark for mark, name in {"ก": "fsh", "ข": "hcg", "ค": "estrogen", "ง": "progesterone"}.items() if name == keeper]


PARAMS = {"case": 'hcg', "parts": ('hcg', 'fsh', 'estrogen', 'lh')}
VARIANTS = [{"case": c, "parts": ('estrogen', 'hcg', 'lh', 'fsh')} for c in PICTURE if c != 'hcg']
ANSWER = solve(**PARAMS)
