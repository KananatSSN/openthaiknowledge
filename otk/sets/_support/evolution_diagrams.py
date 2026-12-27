"""What the rock, chromosome-change, evidence, bill and genetic-drift plates show.

Drawn by ``otk.pictures.evolution_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from random import Random

from .process_diagrams import marked

ROCK_STAGES = ("loose", "pressed", "rimmed", "cemented")

#: Chromosomes before and after; each letter is a stretch of genes.
CHROMOSOME_CHANGES = {"deletion": (("ABCDEF",), ("ABEF",)), "duplication": (("ABCDEF",), ("ABCBCDEF",)),
                      "inversion": (("ABCDEF",), ("AEDCBF",)), "translocation": (("ABCDEF", "MNOPQ"), ("ABCDPQ", "MNOEF"))}

EVIDENCE = ("two_wings", "limb_bones", "embryos", "decay")
BILLS = ("cone", "needle", "curved", "hooked")

GENERATIONS = 30
START = 0.6                                 # frequency of R among the parents
#: population: (copies of the gene, seed)
DRIFTS = {"fixed": (20, 10), "lost": (20, 4), "wandering": (20, 2), "steady": (4000, 4)}


def drift(name: str) -> list[float]:
    """Frequency of R in each generation when every copy is drawn at random from the last."""
    copies, seed = DRIFTS[name]
    rng, count = Random(seed), round(START * copies)
    path = [count / copies]
    for _ in range(GENERATIONS):
        count = sum(rng.random() < path[-1] for _ in range(copies))
        path.append(count / copies)
    return path


ROCK_PANELS = marked("rock_cement", ROCK_STAGES)
CHROMOSOME_PANELS = marked("chromosome_changes", tuple(CHROMOSOME_CHANGES))
EVIDENCE_PANELS = marked("evolution_evidence", EVIDENCE)
BILL_PANELS = marked("bird_bills", BILLS)
DRIFT_PANELS = marked("allele_drift", tuple(DRIFTS))
