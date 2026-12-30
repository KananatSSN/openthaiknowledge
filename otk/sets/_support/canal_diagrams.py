"""What the gut, cow-stomach, digestion-step, breathing and circuit plates show.

Drawn by ``otk.pictures.canal_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

GUT = {"gullet": "carries food down to the stomach", "stomach": "churns food with acid", "small": "absorbs most of the food", "large": "takes back water from the waste"}
CHAMBERS = {"rumen": "largest, where microbes ferment cellulose", "reticulum": "honeycomb lining, sends up the cud", "omasum": "leaf-like folds that take up water", "abomasum": "makes acid and pepsin"}
STEPS = {"starch": "starch to maltose", "maltose": "maltose to glucose", "protein": "protein to short peptides", "fat": "fat to fatty acids and glycerol"}
BREATHS = {"frog": "mouth pushes air into the lungs", "human": "diaphragm pulls air into the lungs", "bird": "air sacs pass air one way through the lungs", "insect": "tubes carry air straight to the tissues"}
#: Vessels at the heart: (oxygen in percent, where the blood goes).
VESSELS = {"lung_vein": (99, "heart"), "aorta": (97, "body"), "lung_artery": (75, "lungs"), "cava": (75, "heart")}

GUT_PLATES = balanced("numbered_gut", tuple(GUT))
CHAMBER_PLATES = balanced("cow_stomach_chambers", tuple(CHAMBERS))
STEP_PANELS = balanced("digesting_steps", tuple(STEPS))
BREATH_PANELS = balanced("how_air_gets_in", tuple(BREATHS))
VESSEL_PLATES = balanced("vessels_at_the_heart", tuple(VESSELS))
