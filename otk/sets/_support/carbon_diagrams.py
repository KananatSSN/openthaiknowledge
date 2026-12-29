"""What the glucose-road, acid-skeleton, ATP-ledger, amino-acid and polysaccharide plates show.

Drawn by ``otk.pictures.carbon_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ROAD = ("spend", "oxidise", "earn", "release")
#: Acids: (carbon atoms, carboxyl groups, C=O inside the chain, OH group).
ACIDS = {"ketoglutarate": (5, 2, True, False), "succinate": (4, 2, False, False), "citrate": (6, 3, False, True), "oxaloacetate": (4, 2, True, False)}
#: Routes from one glucose: (ATP spent, ATP made, what is left).
LEDGERS = {"yeast": (2, 4, "ethanol"), "muscle": (2, 4, "lactate"), "arsenate": (2, 2, "pyruvate"), "oxygen": (2, 32, "carbon dioxide")}
CHANGES = ("deamination", "decarboxylation", "dehydration", "phosphorylation")
POLYMERS = ("cellulose", "amylose", "amylopectin", "chitin")

ROAD_PLATES = balanced("glucose_road", ROAD)
ACID_PANELS = balanced("acid_skeletons", tuple(ACIDS))
LEDGER_PANELS = balanced("atp_ledgers", tuple(LEDGERS))
CHANGE_PLATES = balanced("amino_changes", CHANGES)
POLYMER_PANELS = balanced("wall_polymers", POLYMERS)
