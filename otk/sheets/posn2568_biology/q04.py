"""Q4: double bonds in unsaturated fatty acids react with oxygen easily, so this plant's fat goes rancid easily (ข)."""

PICTURE = {
    'oxidised': 'bent_oil',
    'solid': 'straight_fat',
    'bilayer': 'phospholipid',
    'rings': 'sterol',
}
# lipid: (double bonds in its fatty acids, phosphate, fused rings)
FACTS = {
    'straight_fat': (0, False, 0),
    'bent_oil': (7, False, 0),
    'phospholipid': (1, True, 0),
    'sterol': (0, False, 4),
}
WANTED = {
    'oxidised': lambda f: f[0] > 1,
    'solid': lambda f: f[0] == 0 and not f[1] and not f[2],
    'bilayer': lambda f: f[1],
    'rings': lambda f: f[2] == 4,
}


def solve(case='oxidised', parts=('straight_fat', 'bent_oil', 'phospholipid', 'sterol')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='oxidised', parts=('straight_fat', 'bent_oil', 'phospholipid', 'sterol')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'oxidised', "parts": ('straight_fat', 'bent_oil', 'phospholipid', 'sterol')}
VARIANTS = [{"case": c, "parts": ('phospholipid', 'straight_fat', 'sterol', 'bent_oil')} for c in PICTURE if c != 'oxidised']
ANSWER = solve(**PARAMS)
