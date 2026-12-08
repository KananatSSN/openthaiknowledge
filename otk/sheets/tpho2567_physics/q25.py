"""Theory 3 d: พลังงานริดเบิร์ก (พลังงานยึดเหนี่ยว) ในแบบจำลอง eta=2pi; ขยายเป็นไอออนคล้ายไฮโดรเจนประจุนิวเคลียส +Ze. eV."""

from math import pi

from ._matter import E, EPS0, EV, H, ME, kinetic, minimise


def solve(charge=1):
    return charge**2 * ME * E**4 / (8 * EPS0**2 * H**2) / EV


def check(charge=1):
    # Minus the numerically minimised total energy with eta = 2 pi.
    _, energy = minimise(
        lambda r: kinetic(2 * pi, r) - charge * E**2 / (4 * pi * EPS0 * r), 1e-13, 1e-8
    )
    return -energy / EV


PARAMS = {"charge": 1}
VARIANTS = [{"charge": 2}, {"charge": 3}, {"charge": 5}]
TOL = 1e-9
ANSWER = solve(**PARAMS)
