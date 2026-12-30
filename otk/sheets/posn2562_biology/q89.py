"""Q89: spikes of unlike length never give children all like one parent in incomplete dominance (ค)."""

PICTURE = {
    'meet': 'meet',
    'spread': 'spread',
    'lean': 'lean',
    'steady': 'steady',
}
# family: (one parent, other parent, lengths among the children)
FACTS = {
    'meet': ('short', 'long', ('middle',)),
    'spread': ('middle', 'middle', ('short', 'middle', 'long')),
    'steady': ('long', 'long', ('long',)),
    'lean': ('middle', 'long', ('middle', 'long')),
}
WANTED = {
    'meet': lambda f: f[2] == lengths("SS", "LL"),
    'spread': lambda f: f[2] == lengths("SL", "SL"),
    'lean': lambda f: f[2] == lengths("SL", "LL"),
    'steady': lambda f: f[2] == lengths("LL", "LL"),
}


def solve(case='meet', parts=('meet', 'spread', 'steady', 'lean')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='meet', parts=('meet', 'spread', 'steady', 'lean')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


LOOK = {0: "short", 1: "middle", 2: "long"}


def lengths(one, two):
    """Lengths among the children, shortest first."""
    return tuple(LOOK[n] for n in sorted({(a + b).count("L") for a in one for b in two}))


def paper():
    """Try every pair of parents of unlike length."""
    kinds = ("SS", "SL", "LL")
    all_like_one = any(lengths(one, two) in (lengths(one, one)[:1], lengths(two, two)[:1]) and len(lengths(one, two)) == 1
                       for one in ("SS", "LL") for two in ("SS", "LL") if one != two)
    never_uniform = all(len(lengths(one, "SL")) > 1 for one in kinds)
    possible = {"ก": True, "ข": lengths("SS", "LL") == ("middle",), "ค": all_like_one or not never_uniform, "ง": lengths("LL", "LL") == ("long",)}
    return [mark for mark, holds in possible.items() if not holds]


PARAMS = {"case": 'meet', "parts": ('meet', 'spread', 'steady', 'lean')}
VARIANTS = [{"case": c, "parts": ('steady', 'meet', 'lean', 'spread')} for c in PICTURE if c != 'meet']
ANSWER = solve(**PARAMS)
