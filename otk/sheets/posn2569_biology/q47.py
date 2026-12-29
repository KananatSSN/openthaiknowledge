"""Q47: which cell is in another tissue than the rest? The bundle sheath cell (ก), round the vein; guard cells, hairs
and subsidiary cells all belong to the epidermis."""

PICTURE = {
    'not epidermis': 'bundle_sheath',
    'opens the pore': 'guard',
    'sticks out': 'hair',
    'beside the guard cells': 'subsidiary',
}
# cell: (tissue, green?, place)
FACTS = {
    'bundle_sheath': ('ground tissue', True, 'round the vein'),
    'guard': ('epidermis', True, 'at the pore'),
    'hair': ('epidermis', False, 'above the surface'),
    'subsidiary': ('epidermis', False, 'beside the guard cells'),
}
WANTED = {
    'not epidermis': lambda f: f[0] != "epidermis",
    'opens the pore': lambda f: f[0] == "epidermis" and f[1],
    'sticks out': lambda f: "above" in f[2],
    'beside the guard cells': lambda f: f[2] == "beside the guard cells",
}


def solve(case='not epidermis', parts=('bundle_sheath', 'guard', 'hair', 'subsidiary')):
    return parts.index(PICTURE[case]) + 1


def check(case='not epidermis', parts=('bundle_sheath', 'guard', 'hair', 'subsidiary')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'not epidermis', "parts": ('bundle_sheath', 'guard', 'hair', 'subsidiary')}
VARIANTS = [{"case": c, "parts": ('hair', 'bundle_sheath', 'subsidiary', 'guard')} for c in PICTURE if c != 'not epidermis']
ANSWER = solve(**PARAMS)
