"""Q16: where does the 18O of inhaled O2 go? Oxygen takes the electrons at complex IV and becomes water (ก).
The oxygen in CO2 comes from the fuel and from water."""

PICTURE = {
    '18O in O2': 'water',
    '14C breathed out': 'carbon_dioxide',
    '32P in phosphate': 'atp',
    '14C in a fatty acid': 'acetyl_coa',
}
# end: (elements it holds that are followed here, made in the electron transport chain?, joins the cycle?)
FACTS = {
    'water': ({'O'}, True, False),
    'carbon_dioxide': ({'C', 'O'}, False, False),
    'atp': ({'C', 'P'}, False, False),
    'acetyl_coa': ({'C'}, False, True),
}
WANTED = {
    '18O in O2': lambda f: f[1],
    '14C breathed out': lambda f: f[0] == {"C", "O"},
    '32P in phosphate': lambda f: "P" in f[0],
    '14C in a fatty acid': lambda f: f[2],
}


def solve(case='18O in O2', parts=('water', 'carbon_dioxide', 'atp', 'acetyl_coa')):
    return parts.index(PICTURE[case]) + 1


def check(case='18O in O2', parts=('water', 'carbon_dioxide', 'atp', 'acetyl_coa')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": '18O in O2', "parts": ('water', 'carbon_dioxide', 'atp', 'acetyl_coa')}
VARIANTS = [{"case": c, "parts": ('atp', 'water', 'acetyl_coa', 'carbon_dioxide')} for c in PICTURE if c != '18O in O2']
ANSWER = solve(**PARAMS)
