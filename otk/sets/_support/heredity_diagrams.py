"""What the child, trisomy, rabbit, carrier-tree and pea-cross plates show.

Drawn by ``otk.pictures.heredity_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Child: (hair, ABO group); curly is HH, wavy Hh and straight hh.
CHILDREN = {"wavy_b": ("wavy", "B"), "straight_a": ("straight", "A"),
            "curly_ab": ("curly", "AB"), "wavy_o": ("wavy", "O")}
#: Chromosomes 21 of a child: m1, m2 are the mother's two, f1, f2 the father's.
SETS_OF_21 = {"both_homologues": ("m1", "m2", "f1"), "same_twice": ("m1", "m1", "f1"),
              "from_father": ("m1", "f1", "f2"), "usual": ("m1", "f1")}
#: Coats from the most to the least dominant allele.
COATS = ("agouti", "chinchilla", "himalayan", "albino")
#: Person of the family tree whose number is asked for.
RELATIVES = ("sure_carrier", "affected", "clear_male", "maybe_carrier")
#: Cross: the kinds of seed (round?, yellow?) of its parents, its first offspring, and what they give in turn.
PEA_CROSSES = {
    "one_trait": (((1, 1), (1, 0)), ((1, 1),), {(1, 1): 3, (1, 0): 1}),
    "two_traits": (((1, 1), (0, 0)), ((1, 1),), {(1, 1): 9, (1, 0): 3, (0, 1): 3, (0, 0): 1}),
    "test_cross": (((1, 1), (1, 0)), ((1, 1), (1, 0)), {(1, 1): 1, (1, 0): 1}),
    "pure_line": (((1, 1), (1, 1)), ((1, 1),), {(1, 1): 4}),
}

CHILD_PANELS = balanced("child_traits", tuple(CHILDREN))
TRISOMY_PANELS = balanced("trisomy_sets", tuple(SETS_OF_21))
RABBIT_PANELS = balanced("rabbit_coats", COATS)
CARRIER_TREES = balanced("carrier_tree", RELATIVES)
PEA_PANELS = balanced("pea_crosses", tuple(PEA_CROSSES))
