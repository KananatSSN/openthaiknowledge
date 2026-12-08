"""Lab 3: I_DSS from sqrt(I_DS) = sqrt(I_DSS)(1 - V_GS/V_P): I_DSS = intercept^2 (mA).

Readings: V_GS in mV, V_R in mV across R_js (ohm), so I_DS = V_R/R_js. Official: 18.4 mA by least
squares (printed 18.1 mA from the hand-drawn line).
"""

from math import sqrt

from ._lab import fit, np_fit

SOURCE_VGS = (0.0, -324.0, -655.0, -978.0, -1302.0, -1626.0)
SOURCE_VR = (174.0, 124.0, 80.7, 43.7, 15.5, 1.0)


def solve(vgs_mv=SOURCE_VGS, vr_mv=SOURCE_VR, r_js=10.0):
    _, intercept = fit(vgs_mv, [sqrt(v / r_js) for v in vr_mv])
    return intercept**2


def check(vgs_mv=SOURCE_VGS, vr_mv=SOURCE_VR, r_js=10.0):
    # Fit in amperes and volts, then convert back to mA.
    _, intercept = np_fit([v / 1000 for v in vgs_mv], [sqrt(v * 1e-3 / r_js) for v in vr_mv])
    return intercept**2 * 1000


PARAMS = {"vgs_mv": SOURCE_VGS, "vr_mv": SOURCE_VR, "r_js": 10.0}
VARIANTS = [
    {"vgs_mv": (0.0, -300.0, -600.0, -900.0, -1200.0), "vr_mv": (150.0, 104.0, 66.0, 37.0, 16.5), "r_js": 10.0},
    {"vgs_mv": (0.0, -400.0, -800.0, -1200.0), "vr_mv": (210.0, 134.0, 75.0, 33.5), "r_js": 10.0},
    {"vgs_mv": (0.0, -250.0, -500.0, -750.0, -1000.0), "vr_mv": (95.0, 70.0, 48.5, 31.0, 17.5), "r_js": 10.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
