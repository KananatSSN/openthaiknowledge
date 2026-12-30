"""What the skull, flower-child, allele-slot, flower-spike and hybrid-fate plates show.

Drawn by ``otk.pictures.hybrid_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Skulls: (brain in cubic centimetres, spine joins underneath as in upright walkers).
SKULLS = {"chimp": (390, False), "lucy": (430, True), "erectus": (950, True), "modern": (1350, True)}
#: Child of a red and a white pure parent.
CHILDREN = {"red": "all red", "white": "all white", "blend": "pink all over", "both": "red patches and white patches"}
#: Cells: (copies of the gene, different alleles among them).
SLOTS = {"unlike": (2, 2), "alike": (2, 1), "single": (1, 1), "triple": (3, 3)}
#: Spike lengths: (one parent, other parent, lengths among the children).
SPIKES = {"meet": ("short", "long", ("middle",)), "spread": ("middle", "middle", ("short", "middle", "long")), "steady": ("long", "long", ("long",)), "lean": ("middle", "long", ("middle", "long"))}
#: Hybrid plants: (F1 grows up, F1 sets seed, F2 is strong).
FATES = {"dies": (False, False, False), "sterile": (True, False, False), "breakdown": (True, True, False), "fits": (True, True, True)}

SKULL_PANELS = balanced("four_skulls_side", tuple(SKULLS))
CHILD_PANELS = balanced("child_of_red_and_white", tuple(CHILDREN))
SLOT_PANELS = balanced("allele_slots_in_a_cell", tuple(SLOTS))
SPIKE_PANELS = balanced("flower_spike_families", tuple(SPIKES))
HYBRID_PANELS = balanced("fate_of_a_hybrid_plant", tuple(FATES))
