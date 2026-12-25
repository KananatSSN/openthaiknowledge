"""Q6: what accepts electrons as glucose is oxidised and carries them to the
electron transport system? NAD+, the paper's option ก; NADH is its loaded form
and NADP+/NADPH work in photosynthesis.

The generator names a reaction and asks for the coenzyme that goes in: the
empty form where a substrate is oxidised, the loaded form where one is reduced."""

EMPTY = {"respiration": "NAD⁺", "photosynthesis": "NADP⁺"}
LOADED = {"respiration": "NADH", "photosynthesis": "NADPH"}

# reaction: (pathway, what the coenzyme does)
REACTIONS = {
    "g3p_oxidation": ("respiration", "accepts"), "pyruvate_oxidation": ("respiration", "accepts"),
    "isocitrate_oxidation": ("respiration", "accepts"), "complex_i": ("respiration", "gives"),
    "lactate_fermentation": ("respiration", "gives"),
    "photosystem_i": ("photosynthesis", "accepts"), "calvin_reduction": ("photosynthesis", "gives"),
}
# The other partner's (hydrogens, charge) before and after, for the check. In the
# light reactions and at complex I the partner is a carrier, so only electrons count.
ELECTRONS_LOST_BY_PARTNER = {
    "g3p_oxidation": 2, "pyruvate_oxidation": 2, "isocitrate_oxidation": 2, "complex_i": -2,
    "lactate_fermentation": -2, "photosystem_i": 2, "calvin_reduction": -2}
IN_CHLOROPLAST = {"photosystem_i", "calvin_reduction"}


def solve(reaction="g3p_oxidation"):
    pathway, role = REACTIONS[reaction]
    return (EMPTY if role == "accepts" else LOADED)[pathway]


def check(reaction="g3p_oxidation"):
    """The coenzyme must take what its partner loses: it goes in empty if that is positive."""
    name = "NADP" if reaction in IN_CHLOROPLAST else "NAD"
    return name + ("⁺" if ELECTRONS_LOST_BY_PARTNER[reaction] > 0 else "H")


PARAMS = {"reaction": "g3p_oxidation"}
VARIANTS = [{"reaction": r} for r in REACTIONS if r != "g3p_oxidation"]
ANSWER = solve(**PARAMS)
