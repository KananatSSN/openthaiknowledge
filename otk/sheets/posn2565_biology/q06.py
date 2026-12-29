"""Q6: fatty acids break into more acetyl CoA than sugar does (ง)."""

PICTURE = {
    'most': 'sixteen',
    'least': 'glucose',
    'four': 'eight',
    'six': 'twelve',
}
# fuel: carbon atoms that end up in acetyl CoA
FACTS = {
    'glucose': 4,
    'eight': 8,
    'twelve': 12,
    'sixteen': 16,
}
WANTED = {
    'most': lambda f: f // 2 == 8,
    'least': lambda f: f // 2 == 2,
    'four': lambda f: f // 2 == 4,
    'six': lambda f: f // 2 == 6,
}


def solve(case='most', parts=('glucose', 'eight', 'twelve', 'sixteen')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='most', parts=('glucose', 'eight', 'twelve', 'sixteen')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'most', "parts": ('glucose', 'eight', 'twelve', 'sixteen')}
VARIANTS = [{"case": c, "parts": ('twelve', 'glucose', 'sixteen', 'eight')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
