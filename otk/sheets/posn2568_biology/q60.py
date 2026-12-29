"""Q60: blood loses pressure in the gill capillaries and gains oxygen (ข)."""

PICTURE = {
    'after': 'from_gills',
    'before': 'to_gills',
    'back': 'body_vein',
    'pump': 'heart',
}
# place: (order after the heart, oxygen)
FACTS = {
    'heart': (0, 'low'),
    'to_gills': (1, 'low'),
    'from_gills': (2, 'high'),
    'body_vein': (3, 'low'),
}
WANTED = {
    'after': lambda f: f[1] == "high",
    'before': lambda f: f[0] == 1,
    'back': lambda f: f[0] == 3,
    'pump': lambda f: f[0] == 0,
}


def solve(case='after', parts=('heart', 'to_gills', 'from_gills', 'body_vein')):
    return parts.index(PICTURE[case]) + 1


def check(case='after', parts=('heart', 'to_gills', 'from_gills', 'body_vein')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'after', "parts": ('heart', 'to_gills', 'from_gills', 'body_vein')}
VARIANTS = [{"case": c, "parts": ('from_gills', 'heart', 'body_vein', 'to_gills')} for c in PICTURE if c != 'after']
ANSWER = solve(**PARAMS)
