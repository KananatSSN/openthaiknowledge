"""Theory 3 l: อัตราส่วนความสูงภูเขาสูงสุดบนดาวสองดวงที่ทำจากผลึกเดียวกัน."""

from . import q32
from ._matter import MP


def solve(home_mass=6.0e24, other_mass=0.64e24):
    return (home_mass / other_mass) ** (1 / 3)


def check(home_mass=6.0e24, other_mass=0.64e24):
    # Ratio of two full k) evaluations with N = M/mp.
    return q32.solve(total_mass_number=other_mass / MP) / q32.solve(
        total_mass_number=home_mass / MP
    )


PARAMS = {"home_mass": 6.0e24, "other_mass": 0.64e24}
VARIANTS = [
    {"home_mass": 6.0e24, "other_mass": 0.33e24},
    {"home_mass": 6.0e24, "other_mass": 4.9e24},
    {"home_mass": 1.9e27, "other_mass": 6.0e24},
]
TOL = 1e-10
ANSWER = solve(**PARAMS)
