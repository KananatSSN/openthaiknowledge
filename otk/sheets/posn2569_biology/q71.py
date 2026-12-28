"""Q71: turbulence grows with the speed of flow, so it is least likely in capillaries, where blood is slowest, not in the
inferior vena cava (ง is the wrong statement)."""

PICTURE = {
    'least': 'capillary',
    'fat': 'fatty_artery',
    'valve': 'narrow_valve',
    'layers': 'healthy_artery',
}
# vessel: (speed of flow, narrowed by, turbulent?)
FACTS = {
    'healthy_artery': (3, None, False),
    'fatty_artery': (4, 'fat', True),
    'narrow_valve': (5, 'valve', True),
    'capillary': (1, None, False),
}
WANTED = {
    'least': lambda f: f[0] == min(g[0] for g in FACTS.values()),
    'fat': lambda f: f[1] == "fat",
    'valve': lambda f: f[1] == "valve",
    'layers': lambda f: f[0] > 1 and not f[2],
}


def solve(case='least', parts=('healthy_artery', 'fatty_artery', 'narrow_valve', 'capillary')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='least', parts=('healthy_artery', 'fatty_artery', 'narrow_valve', 'capillary')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'least', "parts": ('healthy_artery', 'fatty_artery', 'narrow_valve', 'capillary')}
VARIANTS = [{"case": c, "parts": ('narrow_valve', 'healthy_artery', 'capillary', 'fatty_artery')} for c in PICTURE if c != 'least']
ANSWER = solve(**PARAMS)
