"""What the community, nest-map, far-travel, sulphur-store and warming-gas plates show.

Drawn by ``otk.pictures.sulphur_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Field notes: (level of life they describe, what is counted).
COUNTS = {"kinds": ("community", "how many of each kind"), "ages": ("population", "one kind sorted by age"), "births": ("population", "births and deaths of one kind"), "places": ("population", "where one kind stands")}
#: Nests seen from above: (pattern, cause).
MAPS = {"even": ("uniform", "each pair guards its own ground"), "bunch": ("clumped", "food lies in patches"), "chance": ("random", "seeds fall anywhere"), "bank": ("clumped", "all need the stream bank")}
#: Elements: (form that travels, how far it goes).
TRAVEL = {"carbon": ("carbon dioxide", "round the world by air"), "nitrogen": ("nitrogen gas", "round the world by air"), "phosphorus": ("phosphate in water", "down the river only"), "sulphur": ("sulphur dioxide", "a few days, then acid rain")}
#: Sulphur stores: (place, million tonnes of sulphur, rounded).
STORES = {"mud": ("mud and rock under the sea", 8000000000), "sea": ("dissolved in sea water", 1300000000), "life": ("living things", 8000), "sky": ("air", 5)}
#: Sources of warming gases: (place, gas).
SOURCES = {"paddy": ("flooded rice field", "methane"), "stack": ("power station burning coal", "carbon dioxide"), "fridge": ("leaking old refrigerator", "CFC"), "dress": ("field with much nitrogen fertilizer", "nitrous oxide")}

COUNT_PANELS = balanced("four_ways_to_count_life", tuple(COUNTS))
MAP_PANELS = balanced("nests_seen_from_above", tuple(MAPS))
TRAVEL_PANELS = balanced("how_far_four_elements_go", tuple(TRAVEL))
STORE_PLATES = balanced("where_sulphur_is_kept", tuple(STORES))
SOURCE_PANELS = balanced("four_sources_of_warming_gas", tuple(SOURCES))
