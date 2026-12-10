"""Lab 2: current through R_z from V_R, with the sum of relative errors. Volts, ohms; answer dI in mA.

Source: V_R = 2.35 +- 0.05 V over 100 +- 1 ohm -> I = 23.5 +- 0.7 mA.
"""


def solve(v_r=2.35, dv_r=0.05, r=100.0, dr=1.0):
    current = v_r / r * 1000
    return current * (dv_r / v_r + dr / r)


def check(v_r=2.35, dv_r=0.05, r=100.0, dr=1.0):
    # Linear propagation with numeric partial derivatives (central differences).
    def current(v, res):
        return v / res * 1000

    h_v, h_r = v_r * 1e-6, r * 1e-6
    di_dv = (current(v_r + h_v, r) - current(v_r - h_v, r)) / (2 * h_v)
    di_dr = (current(v_r, r + h_r) - current(v_r, r - h_r)) / (2 * h_r)
    return abs(di_dv) * dv_r + abs(di_dr) * dr


PARAMS = {"v_r": 2.35, "dv_r": 0.05, "r": 100.0, "dr": 1.0}
VARIANTS = [{"v_r": 0.948, "dv_r": 0.007, "r": 100.0, "dr": 1.0}, {"v_r": 0.418, "dv_r": 0.004, "r": 100.0, "dr": 1.0}, {"v_r": 1.03, "dv_r": 0.007, "r": 100.0, "dr": 1.0}]
TOL = 1e-7
ANSWER = solve(**PARAMS)
