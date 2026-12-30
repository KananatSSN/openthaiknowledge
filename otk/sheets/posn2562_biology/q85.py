"""Q85: pure in all three genes yet unlike the parents is 7 of 64, not 9 (ก is false)."""

from itertools import product

PICTURE = {
    'new_pure': 'new_pure',
    'old_look': 'old_look',
    'old_pure': 'old_pure',
    'new_look': 'new_look',
}
# grid: squares of sixty-four that are marked
FACTS = {
    'new_pure': 7,
    'old_pure': 1,
    'old_look': 27,
    'new_look': 37,
}
WANTED = {
    'new_pure': lambda n: n == count(lambda pure, new: pure and new),
    'old_look': lambda n: n == count(lambda pure, new: not new),
    'old_pure': lambda n: n == count(lambda pure, new: pure and not new),
    'new_look': lambda n: n == count(lambda pure, new: new),
}


def solve(case='new_pure', parts=('new_pure', 'old_pure', 'old_look', 'new_look')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='new_pure', parts=('new_pure', 'old_pure', 'old_look', 'new_look')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def count(wanted):
    """Check every pollen by egg square of TtPpRr selfed."""
    gametes = list(product("Tt", "Pp", "Rr"))
    return sum(bool(wanted(one == two, any((a + b).islower() for a, b in zip(one, two)))) for one in gametes for two in gametes)


def paper():
    """Test the two chances and the two looks."""
    seeds = {(a + b).islower() for a in "Rr" for b in "rr"}         # only the seed shape varies
    from_white_father = "purple, round, yellow"                     # PP RR yy mother, pp rr YY father
    claims = {"ก": count(lambda pure, new: pure and new) == 9, "ข": count(lambda pure, new: pure and not new) == 1,
              "ค": len(seeds) == 2, "ง": from_white_father != "purple, round, green"}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'new_pure', "parts": ('new_pure', 'old_pure', 'old_look', 'new_look')}
VARIANTS = [{"case": c, "parts": ('old_look', 'new_pure', 'new_look', 'old_pure')} for c in PICTURE if c != 'new_pure']
ANSWER = solve(**PARAMS)
