"""Q10: glutathione joins three amino acids with two peptide bonds (ก)."""

PICTURE = {
    'both': 'glycoprotein',
    'protein': 'protein',
    'sugar': 'sugar',
    'oil': 'oil',
}
# sample: (Benedict, biuret, grease spot)
FACTS = {
    'glycoprotein': (True, True, False),
    'protein': (False, True, False),
    'sugar': (True, False, False),
    'oil': (False, False, True),
}
WANTED = {
    'both': lambda f: f[0] and f[1],
    'protein': lambda f: f == (False, True, False),
    'sugar': lambda f: f == (True, False, False),
    'oil': lambda f: f[2],
}


def solve(case='both', parts=('glycoprotein', 'protein', 'sugar', 'oil')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('glycoprotein', 'protein', 'sugar', 'oil')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Glutathione is glutamate, cysteine and glycine, joined by enzymes and not read from a gene."""
    parts, from_a_gene = ("glutamate", "cysteine", "glycine"), False
    bonds = len(parts) - 1
    biuret = bonds >= 2
    x_is_nucleic = False                                     # nucleic acids fail the biuret test
    claims = {"ก": bonds == 2, "ข": x_is_nucleic, "ค": from_a_gene, "ง": not biuret}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'both', "parts": ('glycoprotein', 'protein', 'sugar', 'oil')}
VARIANTS = [{"case": c, "parts": ('sugar', 'glycoprotein', 'oil', 'protein')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
