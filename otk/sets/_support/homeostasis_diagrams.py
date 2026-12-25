"""What the kidney, acid-base and cold-response plates show.

Drawn by ``otk.pictures.homeostasis_pictures``. A question reads its answer from the
same spec the picture is drawn from.
"""

from __future__ import annotations

import math

from .process_diagrams import marked

URINE_STEPS = ("filtration", "reabsorption", "secretion", "excretion")
NEPHRON_PARTS = ("glomerulus", "proximal", "loop", "distal")
BUFFER_STEPS = ("breath", "enzyme", "acid_out", "base_back")
COLD_GLANDS = ("pituitary", "thyroid", "adrenal", "nerve")
IMBALANCES = ("respiratory_acidosis", "respiratory_alkalosis", "metabolic_acidosis", "metabolic_alkalosis")

#: Blood at rest: pH and hydrogencarbonate in mmol/L, with CO2 at 40 mmHg.
NORMAL = (7.4, 24.0)
#: Hydrogencarbonate gained for each fall of one pH unit when only CO2 changes, mmol/L.
BUFFER_SLOPE = 30.0


def carbonate(ph: float, co2: float) -> float:
    """Hydrogencarbonate (mmol/L) at a pH and a CO2 pressure (mmHg): Henderson-Hasselbalch."""
    return 0.0301 * co2 * 10 ** (ph - 6.1)


def _breathing(co2: float) -> tuple[float, float]:
    """Where blood goes along its buffer line when only CO2 changes."""
    low, high = 6.8, 8.0
    for _ in range(50):
        ph = (low + high) / 2
        if carbonate(ph, co2) < NORMAL[1] - BUFFER_SLOPE * (ph - NORMAL[0]):
            low = ph
        else:
            high = ph
    return ph, carbonate(ph, co2)


def _metabolic(base: float) -> tuple[float, float]:
    """Hydrogencarbonate lost or gained while CO2 stays at 40 mmHg."""
    return 6.1 + math.log10(base / (0.0301 * 40)), base


#: (pH, hydrogencarbonate) before the body has made up for the change.
BLOOD_POINTS = {"respiratory_acidosis": _breathing(72), "respiratory_alkalosis": _breathing(21),
                "metabolic_acidosis": _metabolic(13), "metabolic_alkalosis": _metabolic(38)}

URINE_PLATES = marked("urine_steps", URINE_STEPS)
NEPHRONS = marked("nephron", NEPHRON_PARTS)
BUFFER_MAPS = marked("buffer_map", BUFFER_STEPS)
COLD_MAPS = marked("cold_response", COLD_GLANDS)
BLOOD_GRAPHS = marked("blood_acid_base", IMBALANCES)
