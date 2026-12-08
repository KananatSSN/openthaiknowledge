"""Cl- after mixing 25 cm3 0.20 M NH4Cl with 25 cm3 0.10 M FeCl3: 0.25 mol/dm3."""


def solve(nh4cl_m=0.20, nh4cl_cm3=25, fecl3_m=0.10, fecl3_cm3=25):
    chloride = nh4cl_m * nh4cl_cm3 + 3 * fecl3_m * fecl3_cm3  # mmol
    return chloride / (nh4cl_cm3 + fecl3_cm3)


def check(nh4cl_m=0.20, nh4cl_cm3=25, fecl3_m=0.10, fecl3_cm3=25):
    # Ion inventory in mol, volume in dm3.
    ions = {}
    for salt, conc, vol in (({"NH4+": 1, "Cl-": 1}, nh4cl_m, nh4cl_cm3), ({"Fe3+": 1, "Cl-": 3}, fecl3_m, fecl3_cm3)):
        for ion, count in salt.items():
            ions[ion] = ions.get(ion, 0) + count * conc * vol / 1000
    return ions["Cl-"] / ((nh4cl_cm3 + fecl3_cm3) / 1000)


PARAMS = {"nh4cl_m": 0.20, "nh4cl_cm3": 25, "fecl3_m": 0.10, "fecl3_cm3": 25}
VARIANTS = [
    {"nh4cl_m": 0.10, "nh4cl_cm3": 50, "fecl3_m": 0.20, "fecl3_cm3": 50},
    {"nh4cl_m": 0.30, "nh4cl_cm3": 20, "fecl3_m": 0.10, "fecl3_cm3": 30},
    {"nh4cl_m": 0.15, "nh4cl_cm3": 40, "fecl3_m": 0.05, "fecl3_cm3": 10},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
