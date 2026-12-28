"""What the protein-route, membrane-crossing, Krebs-cycle, tracer and fermentation plates show.

Drawn by ``otk.pictures.pathway_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ROUTE_PARTS = ("free_ribosome", "rough_er", "golgi", "lysosome")
CROSSINGS = ("lipid_layer", "aquaporin", "glucose_carrier", "sodium_pump")
#: Carbon atoms in each numbered acid of the Krebs-cycle plate.
KREBS_ACIDS = {"pyruvate": 3, "ketoglutarate": 5, "succinate": 4, "oxaloacetate": 4}
TRACER_ENDS = ("water", "carbon_dioxide", "atp", "acetyl_coa")
FERMENT_STEPS = ("glycolysis", "nad_return", "pyruvate_link", "electron_chain")

ROUTE_PLATES = balanced("protein_route", ROUTE_PARTS)
CROSSING_PLATES = balanced("water_crossing", CROSSINGS)
KREBS_PLATES = balanced("krebs_acids", tuple(KREBS_ACIDS))
TRACER_PLATES = balanced("tracer_ends", TRACER_ENDS)
FERMENT_PLATES = balanced("fermentation_map", FERMENT_STEPS)
