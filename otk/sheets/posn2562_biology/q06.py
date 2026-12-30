"""Q6: yeast with air uses FADH2 as a reducer in making ATP; the other claims fail (ก)."""

PICTURE = {
    'wine': 'wine',
    'air': 'air',
    'sour': 'sour',
    'boiled': 'boiled',
}
# cell: (what is left, carbon dioxide, rough ATP) from one glucose
FACTS = {
    'air': ('water', 6, 30),
    'wine': ('ethanol', 2, 2),
    'sour': ('lactate', 0, 2),
    'boiled': ('glucose', 0, 0),
}
WANTED = {
    'wine': lambda f: f[0] == "ethanol",
    'air': lambda f: f[2] > 10,
    'sour': lambda f: f[0] == "lactate",
    'boiled': lambda f: f[2] == 0,
}


def solve(case='wine', parts=('air', 'wine', 'sour', 'boiled')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='wine', parts=('air', 'wine', 'sour', 'boiled')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Yeast breathes in its mitochondria, and lives on without air by making ethanol."""
    claims = {"ก": FACTS["air"][2] > FACTS["wine"][2],      # the extra ATP rides on NADH and FADH2
              "ข": FACTS["wine"][2] == 0,                   # would mean no ATP without air
              "ค": FACTS["wine"][0] == "lactate",
              "ง": False}                                   # the inner mitochondrial membrane, not the cell's
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'wine', "parts": ('air', 'wine', 'sour', 'boiled')}
VARIANTS = [{"case": c, "parts": ('sour', 'air', 'boiled', 'wine')} for c in PICTURE if c != 'wine']
ANSWER = solve(**PARAMS)
