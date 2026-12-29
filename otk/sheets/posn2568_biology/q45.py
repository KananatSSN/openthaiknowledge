"""Q45: root hairs take up potassium mostly by active transport, which needs ATP, so ก is wrong."""

PICTURE = {
    'energy': 'pump',
    'cell_to_cell': 'plasmodesma',
    'walls': 'wall_path',
    'strip': 'casparian',
}
# place: (what it is, needs ATP)
FACTS = {
    'pump': ('membrane', True),
    'plasmodesma': ('symplast', False),
    'wall_path': ('apoplast', False),
    'casparian': ('barrier', False),
}
WANTED = {
    'energy': lambda f: f[1],
    'cell_to_cell': lambda f: f[0] == "symplast",
    'walls': lambda f: f[0] == "apoplast",
    'strip': lambda f: f[0] == "barrier",
}


def solve(case='energy', parts=('pump', 'plasmodesma', 'wall_path', 'casparian')):
    return parts.index(PICTURE[case]) + 1


def check(case='energy', parts=('pump', 'plasmodesma', 'wall_path', 'casparian')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'energy', "parts": ('pump', 'plasmodesma', 'wall_path', 'casparian')}
VARIANTS = [{"case": c, "parts": ('wall_path', 'pump', 'casparian', 'plasmodesma')} for c in PICTURE if c != 'energy']
ANSWER = solve(**PARAMS)
