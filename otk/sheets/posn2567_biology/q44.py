"""Q44: a fighting fish loses its ammonia mainly through the gills, not the kidneys (ง is wrong)."""

PICTURE = {
    'fish': 'gill',
    'flat': 'flame_cell',
    'bee': 'tubules',
    'worm': 'funnel',
}
# organ: (animal, main nitrogen waste)
FACTS = {
    'flame_cell': ('planarian', 'ammonia'),
    'tubules': ('bee', 'uric acid'),
    'funnel': ('earthworm', 'urea'),
    'gill': ('fish', 'ammonia'),
}
WANTED = {
    'fish': lambda f: f[0] == "fish",
    'flat': lambda f: f[0] == "planarian",
    'bee': lambda f: f[1] == "uric acid",
    'worm': lambda f: f[0] == "earthworm",
}


def solve(case='fish', parts=('flame_cell', 'tubules', 'funnel', 'gill')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fish', parts=('flame_cell', 'tubules', 'funnel', 'gill')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fish', "parts": ('flame_cell', 'tubules', 'funnel', 'gill')}
VARIANTS = [{"case": c, "parts": ('funnel', 'flame_cell', 'gill', 'tubules')} for c in PICTURE if c != 'fish']
ANSWER = solve(**PARAMS)
