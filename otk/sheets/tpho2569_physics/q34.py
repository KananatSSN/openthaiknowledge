"""Lab 3: pinch-off V_P from 1/R_DS = 1/R_0 - V_GS/(R_0 V_P): V_P = -intercept/slope. V_GS in mV, R in ohm; V_P in V.

Least squares on the official table gives -1.55 V; the printed hand-drawn line gives -1.80 V.
"""

from ._lab import fit, np_fit

SOURCE_VGS = (0.0, -326.0, -652.0, -978.0)
SOURCE_R = (60.0, 80.0, 103.0, 165.0)


def solve(vgs_mv=SOURCE_VGS, r_ds=SOURCE_R):
    slope, intercept = fit([v / 1000 for v in vgs_mv], [1 / r for r in r_ds])
    return -intercept / slope


def check(vgs_mv=SOURCE_VGS, r_ds=SOURCE_R):
    # x-intercept of the conductance line, fitted in mV and converted after.
    slope, intercept = np_fit(vgs_mv, [1 / r for r in r_ds])
    return -intercept / slope / 1000


PARAMS = {"vgs_mv": SOURCE_VGS, "r_ds": SOURCE_R}
VARIANTS = [
    {"vgs_mv": (0.0, -300.0, -600.0, -900.0), "r_ds": (55.0, 68.0, 88.0, 125.0)},
    {"vgs_mv": (0.0, -400.0, -800.0, -1200.0), "r_ds": (70.0, 93.0, 140.0, 280.0)},
    {"vgs_mv": (0.0, -250.0, -500.0), "r_ds": (62.0, 74.0, 92.0)},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
