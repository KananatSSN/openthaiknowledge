"""Q74: animals with an open circulation have no separate lymph vessels, so ก is the wrong statement."""

PICTURE = {
    'takes up': 'lymph_capillary',
    'node': 'lymph_node',
    'return': 'vein',
    'source': 'blood_capillary',
}
# part: (order on the way of the fluid, what it does)
FACTS = {
    'blood_capillary': (1, 'fluid leaves'),
    'lymph_capillary': (2, 'fluid enters'),
    'lymph_node': (3, 'filters'),
    'vein': (4, 'returns fluid to the blood'),
}
WANTED = {
    'takes up': lambda f: f[1] == "fluid enters",
    'node': lambda f: f[1] == "filters",
    'return': lambda f: "returns" in f[1],
    'source': lambda f: f[1] == "fluid leaves",
}


def solve(case='takes up', parts=('blood_capillary', 'lymph_capillary', 'lymph_node', 'vein')):
    return parts.index(PICTURE[case]) + 1


def check(case='takes up', parts=('blood_capillary', 'lymph_capillary', 'lymph_node', 'vein')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'takes up', "parts": ('blood_capillary', 'lymph_capillary', 'lymph_node', 'vein')}
VARIANTS = [{"case": c, "parts": ('lymph_node', 'blood_capillary', 'vein', 'lymph_capillary')} for c in PICTURE if c != 'takes up']
ANSWER = solve(**PARAMS)
