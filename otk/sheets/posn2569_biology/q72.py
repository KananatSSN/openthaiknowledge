"""Q72: exercise raises cardiac output through less parasympathetic activity, hormones and greater venous return as well as
sympathetic nerves, so 'only sympathetic' is the wrong statement (ง)."""

PICTURE = {
    'most': 'exercise',
    'rest': 'rest',
    'failing': 'failing',
    'blood loss': 'blood_loss',
}
# ventricle: (fullest mL, emptiest mL, beats a minute)
FACTS = {
    'rest': (120, 50, 60),
    'exercise': (140, 30, 160),
    'failing': (190, 150, 80),
    'blood_loss': (70, 40, 120),
}
WANTED = {
    'most': lambda f: (f[0] - f[1]) * f[2] == max((g[0] - g[1]) * g[2] for g in FACTS.values()),
    'rest': lambda f: (f[0] - f[1]) * f[2] == 4200,
    'failing': lambda f: f[1] > 100,
    'blood loss': lambda f: f[0] < 100,
}


def solve(case='most', parts=('rest', 'exercise', 'failing', 'blood_loss')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='most', parts=('rest', 'exercise', 'failing', 'blood_loss')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'most', "parts": ('rest', 'exercise', 'failing', 'blood_loss')}
VARIANTS = [{"case": c, "parts": ('failing', 'rest', 'blood_loss', 'exercise')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
