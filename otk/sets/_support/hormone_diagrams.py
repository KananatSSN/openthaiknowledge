"""What the signal-route, pituitary, gland, cortisol, gland-removal and growth plates show.

Drawn by ``otk.pictures.hormone_pictures``. A question reads its answer from the same spec
the picture is drawn from. The levels and curves are rounded and illustrative.
"""

from __future__ import annotations

from .process_diagrams import marked

SIGNAL_ROUTES = ("synapse", "neurohormone", "gland_hormone", "local_signal")
PITUITARY_TARGETS = ("thyroid", "adrenal_cortex", "ovary", "skin")
GLANDS = ("thyroid", "parathyroid", "adrenal", "pancreas")

#: (ACTH, cortisol), where 1 is normal.
CORTISOL_CASES = {"healthy": (1.0, 1.0), "pituitary_tumour": (2.3, 2.2), "adrenal_tumour": (0.15, 2.4),
                  "adrenal_failure": (2.4, 0.15)}

#: gland removed: (what is measured, its unit, normal range, axis range, last day, values at even steps)
REMOVALS = {"parathyroid": ("Ca²⁺", "mg/dL", (8.5, 10.5), (4, 12), 5, (9.6, 8.6, 7.6, 6.9, 6.4, 6.1)),
            "islets": ("glucose", "mg/dL", (70, 100), (0, 400), 5, (88, 210, 290, 330, 350, 360)),
            "adrenal_cortex": ("Na⁺", "mmol/L", (135, 145), (110, 150), 5, (141, 137, 132, 127, 123, 120)),
            "thyroid": ("T4", "µg/dL", (5, 12), (0, 16), 30, (8.5, 4.7, 2.6, 1.4, 0.8, 0.4))}

#: Height in cm at ages 0, 2, 4 ... 20.
HEIGHTS = {"normal": (50, 87, 102, 115, 128, 139, 150, 163, 172, 175, 175),
           "lacks_sth": (50, 78, 88, 96, 103, 109, 115, 120, 125, 128, 130),
           "excess_sth": (50, 92, 113, 133, 153, 172, 189, 203, 213, 220, 224),
           "early_puberty": (50, 90, 110, 131, 148, 154, 156, 156, 156, 156, 156)}

ROUTE_PANELS = marked("signal_routes", SIGNAL_ROUTES)
TARGET_PLATES = marked("pituitary_targets", PITUITARY_TARGETS)
GLAND_PLATES = marked("body_glands", GLANDS)
CORTISOL_PANELS = marked("cortisol_levels", tuple(CORTISOL_CASES))
REMOVAL_PANELS = marked("gland_removal", tuple(REMOVALS))
HEIGHT_GRAPHS = marked("height_curves", tuple(HEIGHTS))
