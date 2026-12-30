"""Q23: a dioecious plant bears male and female flowers on different plants (ข)."""

PICTURE = {
    'apart': 'apart',
    'together': 'together',
    'perfect': 'perfect',
    'mixed': 'mixed',
}
# kind of plant: flowers on plant one and plant two (m male, f female, b both)
FACTS = {
    'apart': ('mmm', 'fff'),
    'together': ('mmf', 'mmf'),
    'perfect': ('bbb', 'bbb'),
    'mixed': ('bbm', 'bbm'),
}
WANTED = {
    'apart': lambda f: set(f[0]) == {"m"} and set(f[1]) == {"f"},
    'together': lambda f: set(f[0]) == {"m", "f"},
    'perfect': lambda f: set(f[0]) == {"b"},
    'mixed': lambda f: set(f[0]) == {"b", "m"},
}


def solve(case='apart', parts=('apart', 'together', 'perfect', 'mixed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='apart', parts=('apart', 'together', 'perfect', 'mixed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Dioecious: every plant carries one sex only, and both sexes are needed."""
    one, two = FACTS["apart"]
    claims = {"ก": "b" in one + two, "ข": len(set(one)) == len(set(two)) == 1 and one != two,
              "ง": set(one) == set(two) == {"m", "f"}}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'apart', "parts": ('apart', 'together', 'perfect', 'mixed')}
VARIANTS = [{"case": c, "parts": ('perfect', 'apart', 'mixed', 'together')} for c in PICTURE if c != 'apart']
ANSWER = solve(**PARAMS)
