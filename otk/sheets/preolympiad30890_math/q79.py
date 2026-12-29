"""ข้อ 79 — ∠ACB = 90° and ∠ABC = 180 − ∠ADC = 35° + x, so ∠OAC = 55° − x and the sum is 55°.

``check`` finds each angle from the exterior angle at C (x = ∠OAC + 25°) on a circle."""
import math

PARAMS = {'dac': 35, 'dea': 25}
ANSWER = 55
VARIANTS = [{'dac': 40}, {'dea': 20}, {'dac': 30, 'dea': 36}]


def solve(dac=35, dea=25):
    return 90 - dac


def check(dac=35, dea=25):
    oac = (90 - dac - dea) / 2                   # from x = oac + dea and x + oac = 90 − dac
    c, d = 2 * oac, 2 * (oac + dac)              # central angles from B
    C, D = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in (c, d)]
    slope = math.degrees(math.atan2(D[1] - C[1], C[0] - D[0]))
    assert abs(slope - dea) < 1e-6               # the line DC meets AB at 25°
    u, v = (D[0] - C[0], D[1] - C[1]), (-1 - C[0], -C[1])
    x = math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))
    return x + oac
