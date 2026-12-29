"""Q12: which statement about water entering a cell is false? Water does not cross the lipid by simple
diffusion faster than through a channel (ง); aquaporins are the fast way."""

PICTURE = {
    'fastest water': 'aquaporin',
    'water without protein': 'lipid_layer',
    'carrier': 'glucose_carrier',
    'active': 'sodium_pump',
}
# way: (what crosses, needs a protein?, downhill?, relative rate for water)
FACTS = {
    'lipid_layer': ('water', False, True, 1),
    'aquaporin': ('water', True, True, 10),
    'glucose_carrier': ('glucose', True, True, 0),
    'sodium_pump': ('Na+', True, False, 0),
}
WANTED = {
    'fastest water': lambda f: f[3] == max(g[3] for g in FACTS.values()),
    'water without protein': lambda f: not f[1],
    'carrier': lambda f: f[0] != "water" and f[2],
    'active': lambda f: not f[2],
}


def solve(case='fastest water', parts=('lipid_layer', 'aquaporin', 'glucose_carrier', 'sodium_pump')):
    return parts.index(PICTURE[case]) + 1


def check(case='fastest water', parts=('lipid_layer', 'aquaporin', 'glucose_carrier', 'sodium_pump')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fastest water', "parts": ('lipid_layer', 'aquaporin', 'glucose_carrier', 'sodium_pump')}
VARIANTS = [{"case": c, "parts": ('glucose_carrier', 'lipid_layer', 'sodium_pump', 'aquaporin')} for c in PICTURE if c != 'fastest water']
ANSWER = solve(**PARAMS)
