"""What the neuron, channel, drug-trace, nerve-chain and painkiller plates show.

Drawn by ``otk.pictures.gateway_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Neurons: (axons, dendrites reaching the cell body, does one stalk split in two?).
NEURONS = {"many": (1, 9, False), "few": (1, 4, False), "two": (1, 1, False), "stalk": (1, 1, True)}
#: Moments in a spike: (sodium gate, potassium gate, voltage in mV).
MOMENTS = {"rest": ("shut", "shut", -70), "rise": ("open", "shut", 10), "fall": ("plugged", "open", -10), "dip": ("shut", "open", -85)}
#: Spikes under a drug: (peak in mV, lowest point after it in mV, how long the spike lasts in ms).
DRUGS = {"less_sodium": (0, -80, 1), "no_potassium": (35, -70, 3), "more_potassium": (35, -95, 1), "no_sodium": (-55, -70, 0)}
#: Four neurons: (nerve side, place in the chain, what the chain ends on).
CHAIN = {"s_first": ("sympathetic", "before the ganglion", "artery"), "s_second": ("sympathetic", "after the ganglion", "artery"), "p_first": ("parasympathetic", "before the ganglion", "gut"), "p_second": ("parasympathetic", "after the ganglion", "gut")}
#: Messengers on receptors: (made by the body?, what it does).
KEYS = {"endorphin": (True, "dulls pain"), "morphine": (False, "dulls pain"), "acetylcholine": (True, "makes muscle shorten"), "norepinephrine": (True, "makes the heart race")}

NEURON_PANELS = balanced("count_the_arms_of_a_neuron", tuple(NEURONS))
MOMENT_PANELS = balanced("gates_at_four_moments", tuple(MOMENTS))
DRUG_PANELS = balanced("spikes_under_four_drugs", tuple(DRUGS))
CHAIN_PLATES = balanced("two_chains_from_the_cord", tuple(CHAIN))
KEY_PANELS = balanced("four_messengers_on_their_locks", tuple(KEYS))
