"""C-Cl bonds formed when all CH4 carbon ends up in CHCl3 (3 C-Cl per molecule)."""

AVOGADRO = 6.02e23


def solve(methane_mol=3.00, chlorines=3):
    return methane_mol * chlorines * AVOGADRO


def check(methane_mol=3.00, chlorines=3):
    # Count C-Cl edges in the product's bond list, then scale by carbon balance.
    product = [("C", "Cl")] * chlorines + [("C", "H")] * (4 - chlorines)
    per_molecule = sum(1 for bond in product if set(bond) == {"C", "Cl"})
    product_mol = methane_mol  # one carbon in, one carbon out
    return product_mol * per_molecule * AVOGADRO


PARAMS = {"methane_mol": 3.00, "chlorines": 3}
VARIANTS = [
    {"methane_mol": 1.50, "chlorines": 3},
    {"methane_mol": 2.00, "chlorines": 2},
    {"methane_mol": 0.500, "chlorines": 3},
]

ANSWER = solve(**PARAMS)
