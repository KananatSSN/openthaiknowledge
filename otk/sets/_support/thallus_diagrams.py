"""What the plant-partner, protist, rotten-wood, algal-pigment and liverwort plates show.

Drawn by ``otk.pictures.thallus_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PARTNERS = ("rhizobium", "anabaena", "spirochaete", "staphylococcus")
LIGHT_PROTISTS = ("euglena", "spirogyra", "volvox", "water_mould")
#: Wood: (lignin left, cellulose left), % of sound wood.
ROTS = {"sound": (100, 100), "white_rot": (15, 80), "brown_rot": (90, 12), "both_gone": (20, 18)}
#: Alga: pigments in its chloroplasts.
ALGAE = {"green": ("Chl a", "Chl b", "Carotenoid"), "red": ("Chl a", "Phycobilin", "Carotenoid"), "diatom": ("Chl a", "Chl c", "Carotenoid"),
         "kelp": ("Chl a", "Chl c", "Carotenoid")}
LIVERWORT_PARTS = ("thallus", "umbrella", "capsule", "spore")

PARTNER_PANELS = balanced("nitrogen_partners", PARTNERS)
PROTIST_LIGHT_PANELS = balanced("light_protists", LIGHT_PROTISTS)
ROT_PANELS = balanced("rotting_wood", tuple(ROTS))
ALGA_PANELS = balanced("algal_pigments", tuple(ALGAE))
LIVERWORT_PLATES = balanced("liverwort_life", LIVERWORT_PARTS)
