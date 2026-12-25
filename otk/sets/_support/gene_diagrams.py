"""What the DNA, replication, transcription, translation and cloning plates show.

Drawn by ``otk.pictures.gene_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from random import Random
from typing import NamedTuple

from .process_diagrams import marked

DNA_PARTS = ("phosphate", "sugar", "base", "hydrogen_bond")
FORK_ENZYMES = ("helicase", "polymerase", "primase", "ligase")
TRANSLATION_STEPS = ("small_subunit", "large_subunit", "growing", "release")
CLONING_STEPS = ("cut", "join", "insert", "copy")


class Template(NamedTuple):
    """A template strand written from its 3' end."""
    asset_id: str
    bases: str


def _templates(count: int) -> tuple[Template, ...]:
    """Six bases each, with every base present, so no two strands read alike."""
    rng, found = Random(2560), []
    while len(found) < count:
        bases = "".join(rng.choice("ACGT") for _ in range(6))
        if set(bases) == set("ACGT") and bases not in found:
            found.append(bases)
    return tuple(Template(f"transcription_{bases.lower()}", bases) for bases in found)


DNA_LADDERS = marked("dna_ladder", DNA_PARTS)
FORKS = marked("replication_fork", FORK_ENZYMES)
TEMPLATES = _templates(40)
TRANSLATION_PANELS = marked("translation_steps", TRANSLATION_STEPS)
CLONING_PLATES = marked("gene_cloning", CLONING_STEPS)
