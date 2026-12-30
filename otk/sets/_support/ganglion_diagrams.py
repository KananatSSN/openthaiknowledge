"""What the synapse, spinal-cord, pupil, head-nerve and voltage plates show.

Drawn by ``otk.pictures.ganglion_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

SYNAPSES = {"normal": "an enzyme clears the transmitter", "no_enzyme": "the transmitter stays and keeps acting", "plugged": "a drug blocks the receptors", "silent": "no transmitter is released"}
CORD = {"white": "wrapped axons inside the cord", "grey": "cell bodies inside the cord", "ganglion": "cell bodies of sensory nerves outside the cord", "nerve": "axons outside the cord"}
#: Pupil width in millimetres and beats in the strip; at rest these are about 5 and 5.
PUPILS = {"alarm": (8, 8), "calm": (3, 3), "drops": (8, 5), "torch": (3, 5)}
NERVES = {"sight": "II carries sight from the retina", "turn": "III moves the eye", "face": "V feels the face", "hearing": "VIII carries hearing and balance"}
#: Voltage traces: (millivolts at rest, furthest millivolts reached).
TRACES = {"rod": (-40, -70), "impulse": (-70, 35), "small": (-70, -60), "hold": (-70, -84)}

SYNAPSE_PANELS = balanced("synapse_faults", tuple(SYNAPSES))
CORD_PLATES = balanced("spinal_cord_cut", tuple(CORD))
PUPIL_PANELS = balanced("pupil_and_pulse", tuple(PUPILS))
NERVE_PANELS = balanced("four_head_nerves", tuple(NERVES))
TRACE_PANELS = balanced("four_voltage_traces", tuple(TRACES))
