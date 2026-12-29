"""Q23: in dry soil the root tip breaks down its amyloplasts, so it follows moisture rather than gravity (ค)."""

PICTURE = {
    'dry': 'to_water',
    'gravity': 'down',
    'light': 'to_light',
    'touch': 'trap',
}
# picture: what it shows
FACTS = {
    'to_light': 'stem bends to the lamp',
    'down': 'root bends down, many starch grains',
    'to_water': 'root bends to moist soil, few starch grains',
    'trap': 'hairs inside the lobes shut a leaf',
}
WANTED = {
    'dry': lambda f: "few" in f,
    'gravity': lambda f: "many" in f,
    'light': lambda f: "lamp" in f,
    'touch': lambda f: "hairs" in f,
}


def solve(case='dry', parts=('to_light', 'down', 'to_water', 'trap')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='dry', parts=('to_light', 'down', 'to_water', 'trap')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'dry', "parts": ('to_light', 'down', 'to_water', 'trap')}
VARIANTS = [{"case": c, "parts": ('to_water', 'to_light', 'trap', 'down')} for c in PICTURE if c != 'dry']
ANSWER = solve(**PARAMS)
