"""Q62: light is the usual natural signal that opens the pores (ก)."""

PICTURE = {
    'turned': 'turned',
    'sun': 'sun',
    'dark': 'dark',
    'noon': 'noon',
}
# plan: hours at which the pores stand open
FACTS = {
    'sun': ((6, 18),),
    'turned': ((0, 6), (18, 24)),
    'dark': (),
    'noon': ((6, 11), (14, 18)),
}
WANTED = {
    'turned': lambda f: any(a >= 18 for a, _ in f),
    'sun': lambda f: f == ((6, 18),),
    'dark': lambda f: not f,
    'noon': lambda f: any(b <= 12 for _, b in f) and any(12 < a < 18 for a, _ in f),
}


def solve(case='turned', parts=('sun', 'turned', 'dark', 'noon')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='turned', parts=('sun', 'turned', 'dark', 'noon')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The opening moves with the lamp, whatever the hour."""
    lamp = {"sun": {6, 9, 15}, "turned": {1, 3, 20}, "dark": set()}       # hours tested with the lamp on
    follows = all(any(a <= hour < b for a, b in FACTS[plan]) for plan, hours in lamp.items() for hour in hours)
    options = {"ก": "light", "ข": "carbon dioxide", "ค": "warmth", "ง": "damp air"}
    return [mark for mark, signal in options.items() if follows and signal == "light"]


PARAMS = {"case": 'turned', "parts": ('sun', 'turned', 'dark', 'noon')}
VARIANTS = [{"case": c, "parts": ('dark', 'sun', 'noon', 'turned')} for c in PICTURE if c != 'turned']
ANSWER = solve(**PARAMS)
