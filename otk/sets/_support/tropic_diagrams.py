"""What the vitamin-uptake, flytrap, cutting, day-length and hormone-pair plates show.

Drawn by ``otk.pictures.tropic_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Into the gut cell and out of it: (how it enters, packed in a chylomicron, vessel it leaves by).
UPTAKE = {"fat_vitamin": ("through the lipid", True, "lymph"), "b_vitamin": ("carrier", False, "blood"), "helped": ("with a helper protein", False, "blood"), "short_fat": ("through the lipid", False, "blood")}
#: Flytrap leaves: (touches on the hairs, how far shut, digestive juice out).
TRAPS = {"idle": (0, "open", False), "one_touch": (1, "open", False), "snapped": (2, "caged", False), "sealed": (9, "sealed", True)}
#: Cuttings: (auxin, cytokinin, roots, new shoots).
CUTTINGS = {"plain": (0, 0, 3, 0), "rooting": (4, 0, 13, 0), "too_strong": (18, 0, 0, 0), "shooting": (1, 12, 0, 4)}
#: Plants: (kind, hours of light in a day, in flower). Both change over at 14 hours.
DAYS = {"tobacco_short": ("tobacco", 10, True), "tobacco_long": ("tobacco", 17, False), "henbane_long": ("henbane", 17, True), "henbane_short": ("henbane", 10, False)}
CRITICAL_HOURS = 14
#: Two hormones on one process: (process, first hormone helps, second hormone helps).
TEAMS = {"branching": ("branching", False, True), "stretching": ("stem growth", True, True), "sprouting": ("germination", True, False), "ageing": ("leaf fall", True, True)}

UPTAKE_PANELS = balanced("vitamin_routes", tuple(UPTAKE))
TRAP_PANELS = balanced("flytrap_states", tuple(TRAPS))
CUTTING_PANELS = balanced("cutting_roots", tuple(CUTTINGS))
DAY_PANELS = balanced("day_length_plants", tuple(DAYS))
TEAM_PANELS = balanced("hormone_teams", tuple(TEAMS))
