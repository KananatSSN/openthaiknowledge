"""Q20: ADH acts on the kidney; oxytocin acts on breast and womb (ค)."""

PICTURE = {
    'adh': 'kidney',
    'birth': 'womb',
    'milk': 'breast',
    'front': 'thyroid',
}
# organ: (hormone, lobe that lets it out, what it does there)
FACTS = {
    'kidney': ('ADH', 'back', 'saves water'),
    'womb': ('oxytocin', 'back', 'squeezes the baby out'),
    'breast': ('oxytocin', 'back', 'squeezes milk out'),
    'thyroid': ('TSH', 'front', 'makes thyroxine'),
}
WANTED = {
    'adh': lambda f: f[0] == "ADH",
    'birth': lambda f: "baby" in f[2],
    'milk': lambda f: "milk" in f[2],
    'front': lambda f: f[1] == "front",
}


def solve(case='adh', parts=('kidney', 'womb', 'breast', 'thyroid')):
    return parts.index(PICTURE[case]) + 1


def check(case='adh', parts=('kidney', 'womb', 'breast', 'thyroid')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Targets of the two hormones let out by the back lobe."""
    adh = {organ for organ, (hormone, _, _) in FACTS.items() if hormone == "ADH"}
    oxytocin = {organ for organ, (hormone, _, _) in FACTS.items() if hormone == "oxytocin"}
    rows = {"ก": ({"kidney", "liver"}, {"breast"}), "ข": ({"liver"}, {"breast", "womb"}), "ค": ({"kidney"}, {"breast", "womb"}), "ง": ({"kidney", "liver"}, {"womb"})}
    return [mark for mark, row in rows.items() if row == (adh, oxytocin)]


PARAMS = {"case": 'adh', "parts": ('kidney', 'womb', 'breast', 'thyroid')}
VARIANTS = [{"case": c, "parts": ('breast', 'kidney', 'thyroid', 'womb')} for c in PICTURE if c != 'adh']
ANSWER = solve(**PARAMS)
