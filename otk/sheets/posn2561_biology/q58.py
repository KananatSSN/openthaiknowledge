"""Q58: cassava with drip water in the open has light, water and leaves (ข)."""

PICTURE = {
    'most': 'drip',
    'dry': 'drought',
    'bare': 'cool',
    'shade': 'shade',
}
# field: (water in the soil, light on the leaf, has working leaves?)
FACTS = {
    'drip': ('wet', 'strong', True),
    'drought': ('dry', 'strong', True),
    'cool': ('dry', 'strong', False),
    'shade': ('wet', 'weak', True),
}
WANTED = {
    'most': lambda f: f == ("wet", "strong", True),
    'dry': lambda f: f[0] == "dry" and f[2],
    'bare': lambda f: not f[2],
    'shade': lambda f: f[1] == "weak",
}


def solve(case='most', parts=('drip', 'drought', 'cool', 'shade')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='most', parts=('drip', 'drought', 'cool', 'shade')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The plant that lacks nothing."""
    options = {"ก": "drought", "ข": "drip", "ค": "cool", "ง": "shade"}
    return [mark for mark, name in options.items() if FACTS[name] == ("wet", "strong", True)]


PARAMS = {"case": 'most', "parts": ('drip', 'drought', 'cool', 'shade')}
VARIANTS = [{"case": c, "parts": ('cool', 'drip', 'shade', 'drought')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
