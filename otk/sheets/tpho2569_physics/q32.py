"""Lab 2: Zener dynamic resistance R_d = dV/dI from the two points with the highest |V_d|.

Readings: V_d in mV, V_R in mV across R_z (ohm), so I = V_R / R_z. Answer in ohms.
Official table: (2170 mV, 10.3 mA) and (1944 mV, 4.68 mA) -> 40.2 ohm (40 +- 13).
"""

SOURCE_VD = (2170.0, 1944.0, 1820.0, 1734.0, 1665.0, 1605.0, 1550.0, 1499.0, 1446.0, 1390.0, 1330.0, 1260.0)
SOURCE_VR = (1030.0, 468.0, 299.0, 214.0, 162.0, 126.0, 100.0, 79.3, 62.3, 48.0, 35.6, 25.0)


def solve(vd_mv=SOURCE_VD, vr_mv=SOURCE_VR, r_z=100.0):
    pairs = sorted(zip(vd_mv, vr_mv), reverse=True)[:2]
    (v1, r1), (v2, r2) = pairs
    return (v1 - v2) / ((r1 - r2) / r_z)


def check(vd_mv=SOURCE_VD, vr_mv=SOURCE_VR, r_z=100.0):
    # Work in conductance: dI/dV between the two largest-voltage readings, then invert.
    top = max(range(len(vd_mv)), key=lambda k: vd_mv[k])
    second = max((k for k in range(len(vd_mv)) if k != top), key=lambda k: vd_mv[k])
    conductance = (vr_mv[top] / r_z - vr_mv[second] / r_z) / (vd_mv[top] - vd_mv[second])
    return 1 / conductance


PARAMS = {"vd_mv": SOURCE_VD, "vr_mv": SOURCE_VR, "r_z": 100.0}
VARIANTS = [
    {"vd_mv": (1820.0, 2010.0, 2150.0, 1700.0), "vr_mv": (310.0, 640.0, 960.0, 190.0), "r_z": 100.0},
    {"vd_mv": (5120.0, 5210.0, 5260.0), "vr_mv": (220.0, 580.0, 790.0), "r_z": 100.0},
    {"vd_mv": (3300.0, 3350.0, 3380.0, 3250.0), "vr_mv": (410.0, 720.0, 905.0, 250.0), "r_z": 150.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
