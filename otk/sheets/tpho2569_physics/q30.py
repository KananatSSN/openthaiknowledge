"""Lab 2: ideality factor from ln I = (q/(n kB T)) V_d + ln I_s, fitted for V_d > 700 mV.

Readings: V_d in mV, I in mA. The official table gives slope 0.0368 /mV, n = 1.06 (printed 1.1 +- 0.1).
"""

from ._lab import KB, Q, T, fit, ln, np_fit

SOURCE_VD = (786.0, 764.0, 750.0, 742.0, 734.0, 728.0, 723.0, 718.0, 713.0, 708.0, 703.0)
SOURCE_I = (23.5, 9.48, 5.86, 4.18, 3.22, 2.59, 2.14, 1.80, 1.52, 1.27, 1.09)


def solve(vd_mv=SOURCE_VD, i_ma=SOURCE_I):
    slope, _ = fit([v / 1000 for v in vd_mv], ln(i_ma))
    return Q / (slope * KB * T)


def check(vd_mv=SOURCE_VD, i_ma=SOURCE_I):
    slope, _ = np_fit([v * 1e-3 for v in vd_mv], ln(i_ma))
    return Q / (KB * T) / slope


PARAMS = {"vd_mv": SOURCE_VD, "i_ma": SOURCE_I}
VARIANTS = [
    {"vd_mv": (710.0, 730.0, 750.0, 770.0, 790.0), "i_ma": (1.21, 2.63, 5.71, 12.4, 26.9)},
    {"vd_mv": (705.0, 720.0, 735.0, 750.0), "i_ma": (0.92, 1.62, 2.85, 5.02)},
    {"vd_mv": (702.0, 724.0, 746.0, 768.0, 790.0, 812.0), "i_ma": (1.05, 1.98, 3.71, 6.98, 13.1, 24.6)},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
