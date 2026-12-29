"""What the pituitary, gland, insulin, testis and uterus plates show.

Drawn by ``otk.pictures.gland_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PITUITARY = ("hypothalamus", "portal", "front_lobe", "back_lobe")
CLOSE_UPS = ("thyroid", "parathyroid", "pineal", "adrenal")
#: Blood beside a muscle cell: (insulin, sugar gates open, glucose left in the blood).
INSULIN = {"healthy": (6, 3, 5), "type_1": (0, 0, 14), "type_2": (6, 0, 14), "fasting": (1, 0, 4)}
TESTIS = ("sperm", "spermatocyte", "sertoli", "leydig")
MONTH = ("shedding", "rebuilding", "ovulation", "luteal")

PITUITARY_PLATES = balanced("pituitary_lobes", PITUITARY)
CLOSE_UP_PANELS = balanced("gland_close_ups", CLOSE_UPS)
INSULIN_PANELS = balanced("insulin_states", tuple(INSULIN))
TESTIS_PLATES = balanced("testis_layers", TESTIS)
MONTH_PLATES = balanced("uterus_month", MONTH)
