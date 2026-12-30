"""What the kidney-stone, balance-organ, body-sign, eye and tongue plates show.

Drawn by ``otk.pictures.oxalate_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

STONE = {"leaf": "holds needles of calcium oxalate", "gut": "takes oxalate in unless calcium binds it first", "kidney": "crystals gather as water is taken back", "ureter": "narrow pipe where a stone sticks and hurts"}
#: Organs that keep water and salt in balance: (animal, organ).
KEEPERS = {"flame": ("planarian", "flame cell"), "coil": ("earthworm", "nephridium"), "threads": ("insect", "Malpighian tubule"), "gill": ("sea fish", "salt cells of the gill")}
#: Signs in the body: (organ, what it does, the side of the nerves that asks for it).
SIGNS = {"pupil": ("pupil", "narrows", "parasympathetic"), "sweat": ("sweat gland", "pours out sweat", "sympathetic"), "heart": ("heart", "beats fast", "sympathetic"), "gauge": ("artery", "pressure rises", "sympathetic")}
EYE = {"exit": "nerve fibres leave and nothing is seen", "sharp": "only cones, sharpest sight", "coat": "tough white coat", "screen": "layer of light-sensing cells"}
#: Tongues: does the (front, back) taste, and are the tastes kept in separate zones?
TONGUES = {"whole": (True, True, False), "zones": (True, True, True), "front_lost": (False, True, False), "back_lost": (True, False, False)}

STONE_PLATES = balanced("oxalate_from_leaf_to_stone", tuple(STONE))
KEEPER_PANELS = balanced("four_keepers_of_water_and_salt", tuple(KEEPERS))
SIGN_PANELS = balanced("four_signs_after_a_pill", tuple(SIGNS))
EYE_PLATES = balanced("where_the_nerve_leaves_the_eye", tuple(EYE))
TONGUE_PANELS = balanced("four_tongue_maps", tuple(TONGUES))
