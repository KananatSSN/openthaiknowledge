"""Air bag: 2NaN3 -> 2Na + 3N2; 325 g NaN3 (65 g/mol) gives 7.50 mol N2 = 168 L at STP."""

from fractions import Fraction

NA, N = 23, 14


def solve(mass_g=325, molar_volume=22.4):
    moles = Fraction(mass_g) / (NA + 3 * N)
    return float(moles * Fraction(3, 2) * Fraction(str(molar_volume)))


def check(mass_g=325, molar_volume=22.4):
    # Nitrogen-atom balance: every N atom of NaN3 ends in N2.
    n_atoms = Fraction(mass_g) / (NA + 3 * N) * 3
    return float(n_atoms / 2 * Fraction(str(molar_volume)))


PARAMS = {"mass_g": 325, "molar_volume": 22.4}
VARIANTS = [{"mass_g": 130}, {"mass_g": 195}, {"mass_g": 260}]

ANSWER = solve(**PARAMS)
