"""Lab 3: R_0 from the intercept of the 1/R_DS against V_GS line: R_0 = 1/intercept (ohm).

Official table: 60.9 ohm by least squares; printed 60.6 ohm from the hand-drawn line.
"""

from . import q34
from ._lab import fit, np_fit


def solve(vgs_mv=q34.SOURCE_VGS, r_ds=q34.SOURCE_R):
    return 1 / fit([v / 1000 for v in vgs_mv], [1 / r for r in r_ds])[1]


def check(vgs_mv=q34.SOURCE_VGS, r_ds=q34.SOURCE_R):
    # Fit resistance in kilo-ohms against volts; intercept is 1/R_0 in 1/kilo-ohm.
    return 1000 / np_fit([v / 1000 for v in vgs_mv], [1000 / r for r in r_ds])[1]


PARAMS = {"vgs_mv": q34.SOURCE_VGS, "r_ds": q34.SOURCE_R}
VARIANTS = q34.VARIANTS
TOL = 1e-9
ANSWER = solve(**PARAMS)
