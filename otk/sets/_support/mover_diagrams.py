"""What the sequence, recessive-count, muscle, soft-body and joint plates show.

Drawn by ``otk.pictures.mover_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

STANDARD = "GATTCAAGCTTGCAATGCCA"
#: The same stretch in four other species.
ROWS = {"nearest": "GATTCAAGCTTGCTATGCCA", "near": "GATACAAGCTCGCAATGTCA", "middling": "GCTTGAAGATTGCAGTGACT", "farthest": "CATGCTAGATAGCGATCCAT"}
#: Recessive turtles among one hundred.
RECESSIVES = {"tenth": 1, "fifth": 4, "three_tenths": 9, "two_fifths": 16}
MUSCLE = {"store": "holds calcium", "actin": "calcium uncovers its sites", "head": "splits ATP and pulls", "tubule": "carries the signal in"}
#: Animals: (support, moves by).
SOFT = {"earthworm": ("water inside", "ring and long muscles in segments"), "jellyfish": ("water inside", "squeezing a bell"),
        "sea_cucumber": ("water inside", "a soft wall and tube feet"), "lobster": ("outer skeleton", "jointed legs")}
#: Joints: number of axes they turn about.
JOINTS = {"ball": 3, "hinge": 1, "pivot": 1, "plane": 0}


def differences(name: str) -> int:
    """Letters that differ from the first row."""
    return sum(a != b for a, b in zip(STANDARD, ROWS[name]))


ROW_PLATES = balanced("dna_letter_rows", tuple(ROWS))
RECESSIVE_PANELS = balanced("recessive_counts", tuple(RECESSIVES))
MUSCLE_PLATES = balanced("calcium_store", tuple(MUSCLE))
SOFT_PANELS = balanced("soft_body_moves", tuple(SOFT))
JOINT_PANELS = balanced("joint_shapes", tuple(JOINTS))
