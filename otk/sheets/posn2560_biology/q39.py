"""Q39: after fertilisation the ovary wall becomes the pericarp and the ovule's wall
becomes the seed coat (ค).

The generator numbers the parts of a cut fruit and asks what one part grew into."""

BECOMES = {"ovary wall": "pericarp", "integument": "seed_coat",
           "polar nuclei": "endosperm", "zygote": "embryo"}
# From the outside in, before and after, for the check.
BEFORE = ("ovary wall", "integument", "polar nuclei", "zygote")
AFTER = ("pericarp", "seed_coat", "endosperm", "embryo")


def solve(origin="ovary wall", parts=("pericarp", "seed_coat", "endosperm", "embryo")):
    return parts.index(BECOMES[origin]) + 1


def check(origin="ovary wall", parts=("pericarp", "seed_coat", "endosperm", "embryo")):
    """Each layer keeps its place from flower to fruit."""
    return parts.index(AFTER[BEFORE.index(origin)]) + 1


PARAMS = {"origin": "ovary wall", "parts": ("pericarp", "seed_coat", "endosperm", "embryo")}
VARIANTS = [{"origin": o, "parts": ("embryo", "pericarp", "seed_coat", "endosperm")}
            for o in BECOMES if o != "ovary wall"]
ANSWER = solve(**PARAMS)
