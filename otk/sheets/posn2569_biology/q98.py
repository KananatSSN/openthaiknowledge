"""Q98: without working Sertoli cells there is no inhibin, so FSH rises, and no sperm are made; LH and testosterone stay
normal (ค)."""

PICTURE = {
    'sertoli': 'sertoli_damage',
    'leydig': 'leydig_damage',
    'pituitary': 'pituitary_damage',
    'healthy': 'healthy',
}
# man: (FSH, LH, testosterone, inhibin), healthy = 100
FACTS = {
    'healthy': (100, 100, 100, 100),
    'sertoli_damage': (220, 105, 100, 15),
    'leydig_damage': (125, 225, 15, 90),
    'pituitary_damage': (12, 10, 14, 25),
}
WANTED = {
    'sertoli': lambda f: f[0] > 150 and f[3] < 50,
    'leydig': lambda f: f[1] > 150 and f[2] < 50,
    'pituitary': lambda f: max(f[:2]) < 50,
    'healthy': lambda f: set(f) == {100},
}


def solve(case='sertoli', parts=('healthy', 'sertoli_damage', 'leydig_damage', 'pituitary_damage')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sertoli', parts=('healthy', 'sertoli_damage', 'leydig_damage', 'pituitary_damage')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sertoli', "parts": ('healthy', 'sertoli_damage', 'leydig_damage', 'pituitary_damage')}
VARIANTS = [{"case": c, "parts": ('leydig_damage', 'healthy', 'pituitary_damage', 'sertoli_damage')} for c in PICTURE if c != 'sertoli']
ANSWER = solve(**PARAMS)
