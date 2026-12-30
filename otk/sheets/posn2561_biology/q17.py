"""Q17: concentrated blood brings thirst and more ADH (ก)."""

PICTURE = {
    'dry': 'dry',
    'soaked': 'soaked',
    'lacking': 'lacking',
    'flooded': 'flooded',
}
# person: (salt in the blood, ADH, urine), each 0 low, 1 usual, 2 high
FACTS = {
    'dry': (2, 2, 0),
    'soaked': (0, 0, 2),
    'lacking': (2, 0, 2),
    'flooded': (0, 2, 0),
}
WANTED = {
    'dry': lambda f: f[0] == f[1] == 2,
    'soaked': lambda f: f[0] == f[1] == 0,
    'lacking': lambda f: f[0] > f[1],
    'flooded': lambda f: f[0] < f[1],
}


def solve(case='dry', parts=('dry', 'soaked', 'lacking', 'flooded')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='dry', parts=('dry', 'soaked', 'lacking', 'flooded')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What a healthy body does when the blood is too concentrated."""
    much = FACTS["dry"][1] == 2
    claims = {"ก": much, "ข": not much, "ค": not much, "ง": False}  # the hypothalamus is stimulated, not held back
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'dry', "parts": ('dry', 'soaked', 'lacking', 'flooded')}
VARIANTS = [{"case": c, "parts": ('lacking', 'dry', 'flooded', 'soaked')} for c in PICTURE if c != 'dry']
ANSWER = solve(**PARAMS)
