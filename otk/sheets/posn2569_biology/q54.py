"""Q54: only C is right (ข): plant Y is a C3 plant whose first stable product is PGA. Plant X is C4: its mesophyll cells
use PEP carboxylase and its bundle sheath cells run the Calvin cycle."""

PICTURE = {
    'first product PGA': 'c3_mesophyll',
    'pep': 'c4_mesophyll',
    'calvin in c4': 'c4_sheath',
    'no fixing': 'epidermis',
}
# cell: (plant, enzyme that fixes CO2, Calvin cycle?)
FACTS = {
    'c4_mesophyll': ('X', 'PEP carboxylase', False),
    'c4_sheath': ('X', 'rubisco', True),
    'c3_mesophyll': ('Y', 'rubisco', True),
    'epidermis': ('X', None, False),
}
WANTED = {
    'first product PGA': lambda f: f[0] == "Y" and f[1] == "rubisco",
    'pep': lambda f: f[1] == "PEP carboxylase",
    'calvin in c4': lambda f: f[0] == "X" and f[2],
    'no fixing': lambda f: f[1] is None,
}


def solve(case='first product PGA', parts=('c4_mesophyll', 'c4_sheath', 'c3_mesophyll', 'epidermis')):
    return parts.index(PICTURE[case]) + 1


def check(case='first product PGA', parts=('c4_mesophyll', 'c4_sheath', 'c3_mesophyll', 'epidermis')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The three printed statements about cells B to F, then the option that lists the true ones."""
    calvin = {"B": True, "C": False, "D": True, "E": True, "F": True}      # C is the mesophyll of the C4 leaf
    true = {"A": all(calvin.values()), "B": FACTS["c4_sheath"][1] == "PEP carboxylase",
            "C": FACTS["c3_mesophyll"][1] == "rubisco"}
    options = {"ก": {"A"}, "ข": {"C"}, "ค": {"B", "C"}, "ง": {"A", "B"}}
    return [option for option, letters in options.items() if letters == {k for k, ok in true.items() if ok}]


PARAMS = {"case": 'first product PGA', "parts": ('c4_mesophyll', 'c4_sheath', 'c3_mesophyll', 'epidermis')}
VARIANTS = [{"case": c, "parts": ('c3_mesophyll', 'c4_mesophyll', 'epidermis', 'c4_sheath')} for c in PICTURE if c != 'first product PGA']
ANSWER = solve(**PARAMS)
