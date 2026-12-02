"""Theory 3 f: พลังงานเฟอร์มีในกล่องหนึ่งมิติ. SI units; numerical adaptation."""

from ._quantum import M, H


def solve(length=1e-09, count=5):
    return H**2 * ((count + 1) // 2) ** 2 / (8 * M * length**2)


def check(length=1e-09, count=5):
    # Fill the explicitly sorted, spin-degenerate spectrum.
    energies = sorted(
        H**2 * level**2 / (8 * M * length**2) for level in range(1, count + 1) for _ in range(2)
    )
    return energies[count - 1]


PARAMS = {"length": 1e-09, "count": 5}
VARIANTS = [
    {"length": 1e-09, "count": 1},
    {"length": 1e-09, "count": 6},
    {"length": 1e-09, "count": 9},
]
TOL = 1e-8
ANSWER = 5.421719045005489e-19
