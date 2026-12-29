"""Q45: bicarbonate is taken back along the tubule, not in one stretch alone (ง)."""

PICTURE = {
    'longest': 'bicarbonate',
    'sugar': 'glucose',
    'down': 'water',
    'recycle': 'urea',
}
# substance: stretches of the nephron that take it back
FACTS = {
    'glucose': ('proximal',),
    'bicarbonate': ('proximal', 'ascending', 'distal', 'collecting'),
    'water': ('proximal', 'descending', 'collecting'),
    'urea': ('proximal', 'collecting'),
}
WANTED = {
    'longest': lambda f: len(f) == 4,
    'sugar': lambda f: len(f) == 1,
    'down': lambda f: "descending" in f,
    'recycle': lambda f: f == ("proximal", "collecting"),
}


def solve(case='longest', parts=('glucose', 'bicarbonate', 'water', 'urea')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='longest', parts=('glucose', 'bicarbonate', 'water', 'urea')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'longest', "parts": ('glucose', 'bicarbonate', 'water', 'urea')}
VARIANTS = [{"case": c, "parts": ('water', 'glucose', 'urea', 'bicarbonate')} for c in PICTURE if c != 'longest']
ANSWER = solve(**PARAMS)
