"""What the nerve, brain and sense-organ plates show.

Drawn by ``otk.pictures.nerve_pictures``. A question reads its answer from the
same spec the picture is drawn from.
"""

from __future__ import annotations

from typing import NamedTuple

from .process_diagrams import marked

SPIKE_PHASES = ("rest", "rising", "falling", "undershoot")
NEURAL_TUBE = ("forebrain", "midbrain", "hindbrain", "spinal_cord")
NERVOUS_SYSTEMS = ("hydra", "starfish", "planarian", "squid")
BRAIN_PARTS = ("cerebrum", "hypothalamus", "medulla", "cerebellum")
SPIN_MOMENTS = ("still", "starting", "steady", "stopped")
COCHLEA_SPOTS = ("base", "lower", "upper", "apex")
EAR_PARTS = ("eardrum", "ossicles", "canals", "cochlea")

#: Share of the brain's top view, percent: cerebrum, optic lobes, cerebellum, medulla.
BRAIN_SHARES = {"fish": (20, 35, 20, 25), "frog": (40, 30, 5, 25), "bird": (60, 15, 18, 7),
                "mammal": (78, 5, 12, 5)}
#: How far each marked spot lies along the cochlea from its base, 0 to 1.
SPOT_PLACES = {"base": 0.06, "lower": 0.34, "upper": 0.64, "apex": 0.94}


class IonFlow(NamedTuple):
    """The ion that a transmitter-gated channel lets through, and which way."""
    asset_id: str
    ion: str
    charge: int
    way: str


class EyeFocus(NamedTuple):
    """Where distant light comes to a focus, in mm behind the cornea."""
    asset_id: str
    focus: int


RETINA = 24                         # mm behind the cornea

SPIKES = marked("action_potential", SPIKE_PHASES)
SYNAPSES = (IonFlow("synapse_na_in", "Na⁺", 1, "in"), IonFlow("synapse_k_out", "K⁺", 1, "out"),
            IonFlow("synapse_cl_in", "Cl⁻", -1, "in"), IonFlow("synapse_ca_in", "Ca²⁺", 2, "in"))
NEURAL_TUBES = marked("neural_tube", NEURAL_TUBE)
NERVOUS_PANELS = marked("nervous_systems", NERVOUS_SYSTEMS)
BRAIN_SECTIONS = marked("brain_section", BRAIN_PARTS)
BRAIN_PANELS = marked("vertebrate_brains", tuple(BRAIN_SHARES))
SPIN_GRAPHS = marked("canal_spin", SPIN_MOMENTS)
COCHLEAS = marked("cochlea", COCHLEA_SPOTS)
EYES = (EyeFocus("eye_focus_front", 20), EyeFocus("eye_focus_behind", 28))
EARS = marked("ear_section", EAR_PARTS)
