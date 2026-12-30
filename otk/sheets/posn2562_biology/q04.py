"""Q4: ATP is made on the matrix side, not between the membranes (ง is false)."""

PICTURE = {
    'last': 'oxygen',
    'iron': 'runner',
    'maker': 'synthase',
    'first': 'first',
}
# member: what it does
FACTS = {
    'first': 'takes electrons from NADH',
    'runner': 'small iron carrier on the outer face',
    'oxygen': 'takes the electrons last and turns to water',
    'synthase': 'lets protons back and makes ATP',
}
WANTED = {
    'last': lambda f: "last" in f,
    'iron': lambda f: "iron" in f,
    'maker': lambda f: "makes ATP" in f,
    'first': lambda f: "NADH" in f,
}


def solve(case='last', parts=('first', 'runner', 'oxygen', 'synthase')):
    return parts.index(PICTURE[case]) + 1


def check(case='last', parts=('first', 'runner', 'oxygen', 'synthase')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about the lettered chain is false."""
    atp_side = "matrix"                                      # the head of the enzyme points inwards
    claims = {"ก": "iron" in FACTS["runner"], "ข": "protons" in FACTS["synthase"], "ค": "last" in FACTS["oxygen"], "ง": atp_side == "between the membranes"}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'last', "parts": ('first', 'runner', 'oxygen', 'synthase')}
VARIANTS = [{"case": c, "parts": ('oxygen', 'first', 'synthase', 'runner')} for c in PICTURE if c != 'last']
ANSWER = solve(**PARAMS)
