"""Lab 3: V_P from the sqrt(I_DS) line: V_P = -intercept/slope (V). Official: -1.82 V."""

from math import sqrt

from . import q36
from ._lab import fit, np_fit


def solve(vgs_mv=q36.SOURCE_VGS, vr_mv=q36.SOURCE_VR, r_js=10.0):
    slope, intercept = fit(vgs_mv, [sqrt(v / r_js) for v in vr_mv])
    return -intercept / slope / 1000


def check(vgs_mv=q36.SOURCE_VGS, vr_mv=q36.SOURCE_VR, r_js=10.0):
    # numpy fit in volts; the root of sqrt(I_DS) = 0 is V_P.
    fwd_slope, fwd_intercept = np_fit([v / 1000 for v in vgs_mv], [sqrt(v / r_js) for v in vr_mv])
    return -fwd_intercept / fwd_slope


PARAMS = {"vgs_mv": q36.SOURCE_VGS, "vr_mv": q36.SOURCE_VR, "r_js": 10.0}
VARIANTS = q36.VARIANTS
TOL = 1e-9
ANSWER = solve(**PARAMS)
