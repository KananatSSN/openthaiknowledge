"""Na2O and K2O (1:1 mol) + 2HNO3 each -> nitrates; 3.72 g nitrate from 2.00 g: 22.0% impurity."""

NA, K, N, OX = 23, 39, 14, 16  # OX: oxygen


def solve(sample_g=2.00, nitrate_g=3.72):
    nitrates = 2 * (NA + N + 3 * OX) + 2 * (K + N + 3 * OX)  # per mol of each oxide
    moles = nitrate_g / nitrates
    oxides = moles * ((2 * NA + OX) + (2 * K + OX))
    return (sample_g - oxides) / sample_g * 100


def check(sample_g=2.00, nitrate_g=3.72):
    # Mass gain route: M2O -> 2MNO3 adds 2*NO3 - O = 108 g per mol of oxide.
    gain = 2 * (N + 3 * OX) - OX
    oxide_pair = (2 * NA + OX) + (2 * K + OX)
    moles = nitrate_g / (oxide_pair + 2 * gain)
    return 100 - moles * oxide_pair / sample_g * 100


PARAMS = {"sample_g": 2.00, "nitrate_g": 3.72}
VARIANTS = [{"sample_g": 2.00, "nitrate_g": 3.00}, {"sample_g": 2.00, "nitrate_g": 3.50}, {"sample_g": 3.00, "nitrate_g": 4.65}]
TOL = 1e-9
ANSWER = solve(**PARAMS)
