"""Q78: type 2 diabetes is commoner than type 1 and is found in both sexes and at all ages (ง)."""

PICTURE = {
    'resist': 'type_2',
    'lack': 'type_1',
    'meal': 'healthy',
    'hungry': 'fasting',
}
# state: (insulin, sugar gates open, glucose left in the blood)
FACTS = {
    'healthy': (6, 3, 5),
    'type_1': (0, 0, 14),
    'type_2': (6, 0, 14),
    'fasting': (1, 0, 4),
}
WANTED = {
    'resist': lambda f: f[2] == 14 and f[0] > 0,
    'lack': lambda f: f[0] == 0,
    'meal': lambda f: f[1] == 3,
    'hungry': lambda f: f[0] == 1,
}


def solve(case='resist', parts=('healthy', 'type_1', 'type_2', 'fasting')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='resist', parts=('healthy', 'type_1', 'type_2', 'fasting')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'resist', "parts": ('healthy', 'type_1', 'type_2', 'fasting')}
VARIANTS = [{"case": c, "parts": ('type_2', 'healthy', 'fasting', 'type_1')} for c in PICTURE if c != 'resist']
ANSWER = solve(**PARAMS)
