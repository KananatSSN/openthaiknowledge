"""Lab 3: R_0 as the slope of V_DS against I_DS in the ohmic region at V_GS = 0 (least squares).

Readings: V_DS and V_R in mV; I_DS = V_R / R_j. Official ohmic points (<= 288 mV) give 61.7 ohm;
the printed hand-drawn line gives 60.0 ohm.
"""

from ._lab import fit, np_fit

SOURCE_VDS = (288.0, 222.0, 177.0, 144.0, 118.0, 92.5, 62.3)
SOURCE_VR = (477.0, 375.0, 305.0, 251.0, 206.0, 164.2, 111.1)


def solve(vds_mv=SOURCE_VDS, vr_mv=SOURCE_VR, r_j=100.0):
    current_ma = [v / r_j for v in vr_mv]
    return fit(current_ma, vds_mv)[0]


def check(vds_mv=SOURCE_VDS, vr_mv=SOURCE_VR, r_j=100.0):
    current_a = [v * 1e-3 / r_j for v in vr_mv]
    return np_fit(current_a, [v * 1e-3 for v in vds_mv])[0]


PARAMS = {"vds_mv": SOURCE_VDS, "vr_mv": SOURCE_VR, "r_j": 100.0}
VARIANTS = [
    {"vds_mv": (60.0, 120.0, 180.0, 240.0), "vr_mv": (101.0, 199.0, 301.0, 398.0), "r_j": 100.0},
    {"vds_mv": (50.0, 100.0, 150.0, 200.0, 250.0), "vr_mv": (68.0, 137.0, 203.0, 271.0, 336.0), "r_j": 100.0},
    {"vds_mv": (80.0, 160.0, 240.0), "vr_mv": (115.0, 232.0, 344.0), "r_j": 150.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
