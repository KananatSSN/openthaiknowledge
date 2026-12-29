"""Q59: partial pressures of oxygen and carbon dioxide set the rate of diffusion directly (ค)."""

PICTURE = {
    'pressure': 'high_place',
    'distance': 'thick_wall',
    'area': 'few_folds',
    'good': 'healthy',
}
# air sac: (oxygen in the air, wall, folds)
FACTS = {
    'healthy': (12, 9, 7),
    'high_place': (4, 9, 7),
    'thick_wall': (12, 30, 7),
    'few_folds': (12, 9, 1),
}
WANTED = {
    'pressure': lambda f: f[0] < 12,
    'distance': lambda f: f[1] > 9,
    'area': lambda f: f[2] == 1,
    'good': lambda f: f == (12, 9, 7),
}


def solve(case='pressure', parts=('healthy', 'high_place', 'thick_wall', 'few_folds')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pressure', parts=('healthy', 'high_place', 'thick_wall', 'few_folds')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pressure', "parts": ('healthy', 'high_place', 'thick_wall', 'few_folds')}
VARIANTS = [{"case": c, "parts": ('thick_wall', 'healthy', 'few_folds', 'high_place')} for c in PICTURE if c != 'pressure']
ANSWER = solve(**PARAMS)
