"""Q89: birds that cannot breed together are different species (ง)."""

PICTURE = {
    'eggs': 'no_young',
    'hybrid': 'sterile',
    'grand': 'fertile',
    'shade': 'colours',
}
# picture: what happens when the birds meet
FACTS = {
    'no_young': 'no chicks',
    'sterile': 'young cannot breed',
    'fertile': 'young breed',
    'colours': 'differ a little, still pair',
}
WANTED = {
    'eggs': lambda f: f == "no chicks",
    'hybrid': lambda f: "cannot breed" in f,
    'grand': lambda f: f == "young breed",
    'shade': lambda f: "a little" in f,
}


def solve(case='eggs', parts=('no_young', 'sterile', 'fertile', 'colours')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='eggs', parts=('no_young', 'sterile', 'fertile', 'colours')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'eggs', "parts": ('no_young', 'sterile', 'fertile', 'colours')}
VARIANTS = [{"case": c, "parts": ('fertile', 'no_young', 'colours', 'sterile')} for c in PICTURE if c != 'eggs']
ANSWER = solve(**PARAMS)
