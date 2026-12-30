"""Q29: type 2 diabetes brings high blood pressure, thirst and much urine; alpha cells are not the cause (ก)."""

PICTURE = {
    'urine': 'kidney',
    'thirst': 'brain',
    'pressure': 'vessel',
    'insulin': 'pancreas',
}
# place: what happens there
FACTS = {
    'brain': 'feels thirst',
    'vessel': 'wall hardens and pressure rises',
    'kidney': 'sugar holds water back so more urine forms',
    'pancreas': 'holds the cells that make insulin',
}
WANTED = {
    'urine': lambda f: "urine" in f,
    'thirst': lambda f: "thirst" in f,
    'pressure': lambda f: "pressure" in f,
    'insulin': lambda f: "insulin" in f,
}


def solve(case='urine', parts=('brain', 'vessel', 'kidney', 'pancreas')):
    return parts.index(PICTURE[case]) + 1


def check(case='urine', parts=('brain', 'vessel', 'kidney', 'pancreas')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which of the three statements hold."""
    text = " ".join(FACTS.values())
    true = {n for n, holds in {1: "pressure" in text, 2: "thirst" in text and "urine" in text, 3: False}.items() if holds}  # insulin comes from beta cells
    rows = {"ก": {1, 2}, "ข": {2, 3}, "ค": {1, 3}, "ง": {1, 2, 3}}
    return [mark for mark, row in rows.items() if row == true]


PARAMS = {"case": 'urine', "parts": ('brain', 'vessel', 'kidney', 'pancreas')}
VARIANTS = [{"case": c, "parts": ('kidney', 'brain', 'pancreas', 'vessel')} for c in PICTURE if c != 'urine']
ANSWER = solve(**PARAMS)
