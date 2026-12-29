"""Q66: protonephridia filter fluid between cells through a closed cap; metanephridia open into the body cavity (ค)."""

PICTURE = {
    'meta': 'funnel',
    'proto': 'flame_cell',
    'gut': 'malpighian',
    'press': 'kidney_tubule',
}
# organ: (animal, takes fluid from)
FACTS = {
    'flame_cell': ('flatworm', 'between cells'),
    'funnel': ('earthworm', 'body cavity'),
    'malpighian': ('insect', 'blood sinus'),
    'kidney_tubule': ('vertebrate', 'capillary knot'),
}
WANTED = {
    'meta': lambda f: f[1] == "body cavity",
    'proto': lambda f: f[1] == "between cells",
    'gut': lambda f: f[0] == "insect",
    'press': lambda f: f[1] == "capillary knot",
}


def solve(case='meta', parts=('flame_cell', 'funnel', 'malpighian', 'kidney_tubule')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='meta', parts=('flame_cell', 'funnel', 'malpighian', 'kidney_tubule')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'meta', "parts": ('flame_cell', 'funnel', 'malpighian', 'kidney_tubule')}
VARIANTS = [{"case": c, "parts": ('malpighian', 'flame_cell', 'kidney_tubule', 'funnel')} for c in PICTURE if c != 'meta']
ANSWER = solve(**PARAMS)
