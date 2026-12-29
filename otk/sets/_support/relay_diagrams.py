"""What the blocked-synapse, brain-chemical, nervous-system, messenger and cone plates show.

Drawn by ``otk.pictures.relay_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Nerve endings on muscle: (acetylcholine let out, receptors free, enzyme clears it).
SYNAPSES = {"botulinum": (False, True, True), "healthy": (True, True, True), "curare": (True, False, True), "nerve_gas": (True, True, False)}
SOURCES = ("substantia_nigra", "raphe", "pineal", "pituitary")
#: Animals: (ganglia in the head, how the nerves run).
PLANS = {"hydra": (False, "net"), "starfish": (False, "ring and arms"), "planaria": (True, "ladder"), "insect": (True, "ventral chain")}
#: Messengers: (made by a nerve cell, carried in blood, receptor place).
MESSENGERS = {"transmitter": (True, False, "membrane"), "steroid": (False, True, "inside"), "neurohormone": (True, True, "membrane"), "local": (False, False, "membrane")}
#: Wavelength each light-sensing cell absorbs best, in nm.
CONES = {"blue": 420, "rod": 498, "green": 534, "red": 564}

SYNAPSE_PANELS = balanced("synapse_blocks", tuple(SYNAPSES))
SOURCE_PLATES = balanced("transmitter_sources", SOURCES)
PLAN_PANELS = balanced("nerve_plans", tuple(PLANS))
MESSENGER_PANELS = balanced("messenger_routes", tuple(MESSENGERS))
CONE_PLATES = balanced("cone_spectra", tuple(CONES))
