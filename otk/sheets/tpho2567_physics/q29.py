"""Theory 3 h: ความร้อนแฝงหลอมเหลวต่อโมเลกุลในหน่วยพลังงานริดเบิร์ก beta."""

from ._matter import EV, MP, RY_EV


def solve(latent_kj=156.0, mass_number=60):
    return latent_kj * 1000 * mass_number * MP / (RY_EV * EV)


def check(latent_kj=156.0, mass_number=60):
    # Molecules per kilogram first, then energy per molecule in eV, then Ry.
    molecules_per_kg = 1 / (mass_number * MP)
    per_molecule_ev = latent_kj * 1000 / molecules_per_kg / EV
    return per_molecule_ev / RY_EV


PARAMS = {"latent_kj": 156.0, "mass_number": 60}
VARIANTS = [
    {"latent_kj": 200.0, "mass_number": 60},
    {"latent_kj": 400.0, "mass_number": 28},
    {"latent_kj": 100.0, "mass_number": 100},
]
TOL = 1e-12
ANSWER = solve(**PARAMS)
