"""Q57: the inputs are water, ADP, Pi and NADP+ for the light reactions and ATP, NADPH and CO2 for carbon fixation (ข).
The cycle's own product is G3P, not glucose."""

PICTURE = {
    'takes nadph': 'reduction',
    'takes co2': 'fixation',
    'makes rubp': 'regeneration',
    'sugar': 'sugar_out',
}
# step: (uses CO2, uses ATP, uses NADPH, carbon leaves the cycle)
FACTS = {
    'fixation': (3, 0, 0, 0),
    'reduction': (0, 6, 6, 0),
    'sugar_out': (0, 0, 0, 3),
    'regeneration': (0, 3, 0, 0),
}
WANTED = {
    'takes nadph': lambda f: f[2] > 0,
    'takes co2': lambda f: f[0] > 0,
    'makes rubp': lambda f: f[1] > 0 and f[2] == 0,
    'sugar': lambda f: f[3] > 0,
}


def solve(case='takes nadph', parts=('fixation', 'reduction', 'sugar_out', 'regeneration')):
    return parts.index(PICTURE[case]) + 1


def check(case='takes nadph', parts=('fixation', 'reduction', 'sugar_out', 'regeneration')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'takes nadph', "parts": ('fixation', 'reduction', 'sugar_out', 'regeneration')}
VARIANTS = [{"case": c, "parts": ('sugar_out', 'fixation', 'regeneration', 'reduction')} for c in PICTURE if c != 'takes nadph']
ANSWER = solve(**PARAMS)
