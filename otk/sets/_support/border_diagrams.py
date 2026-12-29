"""What the membrane-duty, membrane-molecule, mitochondrion-door, sugar-chain and crossing plates show.

Drawn by ``otk.pictures.border_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

DUTIES = {"barrier": "keeps things out", "gate": "lets chosen things through", "signal": "passes a message in", "junction": "joins two cells"}
MOLECULES = {"phospholipid": "makes the double layer", "glycoprotein": "protein with a sugar chain", "cholesterol": "rings between the tails", "channel": "protein with a hole"}
#: What crosses the inner membrane of a mitochondrion, and how.
DOORS = {"electrons": "hands electrons to a carrier", "pyruvate": "moves in through a protein", "oxygen": "slips between the lipids", "swap": "trades places with another"}
SUGARS = {"pectin": "glue between plant cells", "cellulose": "straight fibres of a plant wall", "chitin": "shell of a crab", "amylopectin": "branched store in a plastid"}
WAYS = {"golgi": "vesicle brings a pump", "lipid": "straight through the lipids", "carrier": "down through a carrier", "water": "water through a channel"}

DUTY_PANELS = balanced("surface_duties", tuple(DUTIES))
MOLECULE_PLATES = balanced("membrane_molecules", tuple(MOLECULES))
DOOR_PANELS = balanced("mitochondrion_doors", tuple(DOORS))
SUGAR_PANELS = balanced("sugar_chain_places", tuple(SUGARS))
WAY_PANELS = balanced("crossing_ways", tuple(WAYS))
