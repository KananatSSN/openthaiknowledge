"""What the chloroplast, light, pigment, sugar and sun-leaf plates show.

Drawn by ``otk.pictures.photosynthesis_pictures``. A question reads its answer from the
same spec the picture is drawn from.
"""

from __future__ import annotations

import math

from .process_diagrams import marked

CHLOROPLAST_FLOWS = ("water", "oxygen", "carriers", "sugar")
SUGAR_POOLS = ("pga", "g3p", "starch", "sucrose")

#: Illustrative light curves, not measurements: (ceiling, light at half the ceiling,
#: respiration in the dark). Rates in umol CO2 per square metre a second.
LIGHT_CURVES = {"sugarcane": (55.0, 600.0, 2.5), "rice": (32.0, 380.0, 1.8),
                "dry_rice": (17.0, 200.0, 1.8), "fern": (6.5, 45.0, 0.3)}

#: Rounded shapes of the spectra: (peak in nm, width, height) for each band.
SPECTRA = {
    "chlorophyll_a": ((430, 13, 1.0), (615, 16, 0.12), (662, 10, 0.82)),
    "chlorophyll_b": ((453, 13, 0.92), (600, 15, 0.09), (642, 10, 0.46)),
    "carotenoid": ((424, 12, 0.36), (449, 12, 0.60), (479, 12, 0.56)),
    "action": ((440, 34, 0.62), (520, 60, 0.26), (625, 32, 0.38), (672, 17, 0.62)),
}


def light_rate(name: str, light: float) -> float:
    """Net CO2 uptake at a light level (umol photons per square metre a second)."""
    ceiling, half, dark = LIGHT_CURVES[name]
    return ceiling * light / (half + light) - dark


def absorbed(name: str, wave: float) -> float:
    return sum(height * math.exp(-0.5 * ((wave - peak) / width) ** 2) for peak, width, height in SPECTRA[name])


CHLOROPLASTS = marked("chloroplast_flows", CHLOROPLAST_FLOWS)
LIGHT_GRAPHS = marked("light_curves", tuple(LIGHT_CURVES))
SPECTRUM_GRAPHS = marked("pigment_spectra", tuple(SPECTRA))
SUGAR_ROUTES = marked("sugar_route", SUGAR_POOLS)
LEAF_PAIRS = marked("sun_and_shade_leaf", ("sun", "shade"))
