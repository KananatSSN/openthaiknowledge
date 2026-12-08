"""Molar mass of a vapour: M = mRT/(PV) with V converted from cm3 to dm3."""

R = 0.0821  # L atm / (mol K)


def solve(mass_g=0.50, volume_cm3=250, temperature_k=373, pressure_atm=0.80):
    return mass_g * R * temperature_k / (pressure_atm * volume_cm3 / 1000)


def check(mass_g=0.50, volume_cm3=250, temperature_k=373, pressure_atm=0.80):
    # Moles from PV=nRT first, then mass per mole.
    moles = pressure_atm * (volume_cm3 / 1000) / (R * temperature_k)
    return mass_g / moles


PARAMS = {"mass_g": 0.50, "volume_cm3": 250, "temperature_k": 373, "pressure_atm": 0.80}
VARIANTS = [
    {"mass_g": 0.80, "volume_cm3": 200, "temperature_k": 400, "pressure_atm": 1.00},
    {"mass_g": 1.20, "volume_cm3": 500, "temperature_k": 350, "pressure_atm": 0.90},
    {"mass_g": 0.30, "volume_cm3": 100, "temperature_k": 380, "pressure_atm": 0.75},
]

ANSWER = solve(**PARAMS)
