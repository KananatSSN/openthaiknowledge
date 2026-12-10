"""Empirical C4H6NO2 (100 g/mol); 4.00 g in 10.00 g ethanol boils 2.44 C higher: M=200, C8H12N2O4."""

EMPIRICAL = 4 * 12 + 6 * 1 + 14 + 2 * 16


def solve(mass_g=4.00, solvent_g=10.00, boiling=80.94, pure=78.5, kb=1.22):
    molality = (boiling - pure) / kb
    molar_mass = mass_g / (molality * solvent_g / 1000)
    return round(molar_mass / EMPIRICAL)


def check(mass_g=4.00, solvent_g=10.00, boiling=80.94, pure=78.5, kb=1.22):
    # Try each multiple n and keep the one whose predicted boiling point fits best.
    def predicted(n):
        return pure + kb * (mass_g / (n * EMPIRICAL)) / (solvent_g / 1000)

    return min(range(1, 9), key=lambda n: abs(predicted(n) - boiling))


PARAMS = {"mass_g": 4.00, "solvent_g": 10.00, "boiling": 80.94, "pure": 78.5, "kb": 1.22}
VARIANTS = [
    {"mass_g": 2.00, "solvent_g": 10.00, "boiling": 80.94, "pure": 78.5, "kb": 1.22},
    {"mass_g": 6.00, "solvent_g": 10.00, "boiling": 80.94, "pure": 78.5, "kb": 1.22},
    {"mass_g": 4.00, "solvent_g": 20.00, "boiling": 79.72, "pure": 78.5, "kb": 1.22},
]

ANSWER = solve(**PARAMS)
