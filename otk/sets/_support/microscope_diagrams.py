"""What the field-of-view, micrometer, microscope-image, cytoskeleton and egg-cell plates show.

Drawn by ``otk.pictures.microscope_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from typing import NamedTuple

from .molecule_diagrams import balanced

#: (magnification, brightness) of each view, compared with the reference view.
VIEWS = {"larger_dimmer": (2.5, 0.5), "larger_even": (2.5, 1.0), "same_dimmer": (1.0, 0.5),
         "smaller_brighter": (0.4, 1.25)}
SCOPES = ("compound", "stereo", "sem", "tem")
SKELETON = ("spindle", "cleavage_ring", "microvilli", "hemidesmosome")
EGG_STAGES = ("prophase1_arrest", "metaphase1", "metaphase2", "pronuclei")


class Micrometer(NamedTuple):
    """``stage`` divisions of ``microns`` µm lie exactly over ``ocular`` divisions."""
    asset_id: str
    stage: int
    microns: int
    ocular: int


VIEW_PANELS = balanced("field_views", tuple(VIEWS))
SCOPE_PANELS = balanced("microscope_images", SCOPES)
SKELETON_PANELS = balanced("cytoskeleton_jobs", SKELETON)
EGG_PANELS = balanced("egg_cell_stages", EGG_STAGES)
MICROMETERS = tuple(Micrometer(f"micrometer_{s}_{u}_{o}", s, u, o) for s, u, o in (
    (20, 5, 40), (10, 10, 40), (15, 10, 60), (8, 10, 50), (12, 10, 30), (20, 10, 50), (16, 5, 40),
    (18, 10, 40)))
