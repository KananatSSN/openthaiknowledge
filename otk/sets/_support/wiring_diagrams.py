"""What the spike, brain, quick-answer, nerve-effect, taste, ear and retina plates show.

Drawn by ``otk.pictures.wiring_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Voltage traces after one push: (spikes, milliseconds each spike lasts).
SPIKES = {"normal": (1, 1), "no_sodium": (0, 0), "slow_close": (1, 4), "burst": (4, 1)}
BRAIN = {"cerebrum": "thought and willed movement", "cerebellum": "balance and smooth movement", "brainstem": "breathing and heartbeat", "hypothalamus": "body heat, thirst and hunger"}
#: Quick answers: (place that decides, nerve cells between sense and muscle in that place).
ANSWERS = {"knee": ("spinal cord", 0), "hand": ("spinal cord", 1), "kick": ("cerebrum", 9), "pupil": ("brainstem", 2)}
EFFECTS = {"adrenal": "sympathetic: sends out epinephrine", "pupil": "parasympathetic: pupil narrows", "heart": "parasympathetic: beat slows", "bile": "parasympathetic: gall bladder squeezes"}
TASTE = {"bud": "cells that meet the food", "front": "seventh nerve, front of the tongue", "back": "ninth nerve, back of the tongue", "cortex": "where taste is felt"}
EAR = {"drum": "shaken by sound in the air", "bones": "pass the shaking on", "cochlea": "hair cells make the signal", "canals": "sense turning, not sound"}
#: Places on the retina: (cones, rods) in one small patch.
RETINA = {"fovea": (9, 0), "blind": (0, 0), "near": (4, 5), "edge": (1, 8)}

SPIKE_PANELS = balanced("spike_traces", tuple(SPIKES))
BRAIN_PLATES = balanced("brain_injuries", tuple(BRAIN))
ANSWER_PANELS = balanced("quick_answers", tuple(ANSWERS))
EFFECT_PANELS = balanced("nerve_effects", tuple(EFFECTS))
TASTE_PLATES = balanced("taste_route", tuple(TASTE))
EAR_PLATES = balanced("ear_faults", tuple(EAR))
RETINA_PANELS = balanced("retina_patches", tuple(RETINA))
