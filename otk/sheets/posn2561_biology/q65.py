"""Q65: cats and monkeys differ in ripe follicles and yellow bodies, not in eggs per follicle (ก)."""

PICTURE = {
    'cat_before': 'many_ripe',
    'monkey_before': 'one_ripe',
    'cat_after': 'many_yellow',
    'monkey_after': 'one_yellow',
}
# ovary: (ripe follicles, yellow bodies)
FACTS = {
    'many_ripe': (5, 0),
    'one_ripe': (1, 0),
    'many_yellow': (0, 5),
    'one_yellow': (0, 1),
}
WANTED = {
    'cat_before': lambda f: f[0] > 1,
    'monkey_before': lambda f: f[0] == 1,
    'cat_after': lambda f: f[1] > 1,
    'monkey_after': lambda f: f[1] == 1,
}


def solve(case='cat_before', parts=('many_ripe', 'one_ripe', 'many_yellow', 'one_yellow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cat_before', parts=('many_ripe', 'one_ripe', 'many_yellow', 'one_yellow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """How a cat's ovary differs from a monkey's."""
    claims = {"A": FACTS["many_ripe"][0] != FACTS["one_ripe"][0], "B": FACTS["many_yellow"][1] != FACTS["one_yellow"][1], "C": False, "D": False}
    # C: each ripe follicle holds one egg; D: both release an egg that has not finished meiosis.
    true = {name for name, holds in claims.items() if holds}
    options = {"ก": {"A", "B"}, "ข": {"B", "C"}, "ค": {"B", "D"}, "ง": {"A", "C", "D"}}
    return [mark for mark, said in options.items() if said == true]


PARAMS = {"case": 'cat_before', "parts": ('many_ripe', 'one_ripe', 'many_yellow', 'one_yellow')}
VARIANTS = [{"case": c, "parts": ('many_yellow', 'many_ripe', 'one_yellow', 'one_ripe')} for c in PICTURE if c != 'cat_before']
ANSWER = solve(**PARAMS)
