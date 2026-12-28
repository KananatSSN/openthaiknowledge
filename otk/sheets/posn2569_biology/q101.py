"""Q101: Rhizobium in legume roots and Anabaena in water ferns fix nitrogen in partnership with plants (ก)."""

PICTURE = {
    'nodule': 'rhizobium',
    'azolla': 'anabaena',
    'spiral': 'spirochaete',
    'cluster': 'staphylococcus',
}
# bacterium: (shape or form, home, fixes nitrogen?)
FACTS = {
    'rhizobium': ('rods', 'root nodule', True),
    'anabaena': ('chain with heterocysts', 'leaf of a water fern', True),
    'spirochaete': ('spiral', 'elsewhere', False),
    'staphylococcus': ('cluster of balls', 'elsewhere', False),
}
WANTED = {
    'nodule': lambda f: f[1] == "root nodule",
    'azolla': lambda f: "fern" in f[1],
    'spiral': lambda f: f[0] == "spiral",
    'cluster': lambda f: "balls" in f[0],
}


def solve(case='nodule', parts=('rhizobium', 'anabaena', 'spirochaete', 'staphylococcus')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nodule', parts=('rhizobium', 'anabaena', 'spirochaete', 'staphylococcus')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which printed pair both fix nitrogen and live with plants?"""
    partners = {"Rhizobium", "Anabaena"}
    pairs = {"ก": {"Rhizobium", "Anabaena"}, "ข": {"Escherichia", "mycoplasma"}, "ค": {"Clostridium", "spirochaete"}, "ง": {"Lactobacillus", "Staphylococcus"}}
    return [option for option, pair in pairs.items() if pair <= partners]


PARAMS = {"case": 'nodule', "parts": ('rhizobium', 'anabaena', 'spirochaete', 'staphylococcus')}
VARIANTS = [{"case": c, "parts": ('spirochaete', 'rhizobium', 'staphylococcus', 'anabaena')} for c in PICTURE if c != 'nodule']
ANSWER = solve(**PARAMS)
