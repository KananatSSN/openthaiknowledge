"""What the wheat, colour-vision, gout, family-tree and blood-group plates show.

Drawn by ``otk.pictures.heirs_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Grains with 0 to 6 red alleles among the offspring of each cross.
WHEAT = {"three_pairs": (1, 6, 15, 20, 15, 6, 1), "test_cross": (1, 3, 3, 1, 0, 0, 0), "two_pairs": (1, 4, 6, 4, 1, 0, 0), "pure_lines": (0, 0, 0, 1, 0, 0, 0)}
WHEAT_CROSSES = {"three_pairs": ("AaBbCc", "AaBbCc"), "test_cross": ("AaBbCc", "aabbcc"), "two_pairs": ("AaBbcc", "AaBbcc"), "pure_lines": ("AABBCC", "aabbcc")}
#: Parents: (the mother's two X chromosomes, the father's one); b is colour blind.
SIGHT = {"pure_mother": ("BB", "b"), "carrier": ("Bb", "B"), "carrier_blind": ("Bb", "b"), "blind_mother": ("bb", "B")}
GOUT = {"both_mixed": ("Gg", "Gg"), "pure": ("GG", "gg"), "one_mixed": ("Gg", "gg"), "clear": ("gg", "gg")}
#: Families: people as id: (sex, affected, x, row), and couples as (father, mother, children).
FAMILIES = {
    "male_only": ({1: ("m", 1, 268, 0), 2: ("f", 0, 348, 0), 3: ("m", 0, 84, 1), 4: ("f", 0, 164, 1), 5: ("m", 1, 330, 1), 6: ("f", 0, 410, 1), 7: ("f", 0, 516, 1),
                   8: ("m", 1, 84, 2), 9: ("f", 0, 164, 2), 10: ("m", 1, 290, 2), 11: ("f", 0, 370, 2), 12: ("m", 1, 450, 2)},
                  ((1, 2, (4, 5, 7)), (3, 4, (8, 9)), (5, 6, (10, 11, 12)))),
    "x_linked": ({1: ("m", 1, 268, 0), 2: ("f", 0, 348, 0), 3: ("m", 0, 84, 1), 4: ("f", 0, 164, 1), 5: ("m", 0, 330, 1), 6: ("f", 0, 410, 1), 7: ("m", 0, 516, 1),
                  8: ("m", 1, 64, 2), 9: ("f", 0, 124, 2), 10: ("m", 1, 184, 2), 11: ("m", 0, 330, 2), 12: ("f", 0, 410, 2)},
                 ((1, 2, (4, 5, 7)), (3, 4, (8, 9, 10)), (5, 6, (11, 12)))),
    "mothers": ({1: ("m", 0, 268, 0), 2: ("f", 1, 348, 0), 3: ("m", 0, 84, 1), 4: ("f", 1, 164, 1), 5: ("m", 1, 330, 1), 6: ("f", 0, 410, 1), 7: ("f", 1, 516, 1),
                 8: ("m", 1, 64, 2), 9: ("f", 1, 124, 2), 10: ("m", 1, 184, 2), 11: ("m", 0, 330, 2), 12: ("f", 0, 410, 2)},
                ((1, 2, (4, 5, 7)), (3, 4, (8, 9, 10)), (5, 6, (11, 12)))),
    "hidden": ({1: ("m", 0, 268, 0), 2: ("f", 0, 348, 0), 3: ("m", 0, 84, 1), 4: ("f", 1, 164, 1), 5: ("m", 0, 330, 1), 6: ("f", 0, 410, 1), 7: ("m", 1, 516, 1),
                8: ("m", 0, 84, 2), 9: ("f", 0, 164, 2), 10: ("m", 0, 290, 2), 11: ("f", 0, 370, 2), 12: ("m", 0, 450, 2)},
               ((1, 2, (4, 5, 7)), (3, 4, (8, 9)), (5, 6, (10, 11, 12)))),
}
#: Enzymes made: (GTA, which adds the A sugar; GTB, which adds the B sugar).
ANTIGENS = {"ab": (True, True), "a": (True, False), "b": (False, True), "o": (False, False)}


def family_traits(name):
    """(only men affected, an affected father has an affected son, clear parents have an affected daughter, every child follows the mother)."""
    people, couples = FAMILIES[name]
    ill = {k for k, v in people.items() if v[1]}
    return (all(people[k][0] == "m" for k in ill),
            any(f in ill and k in ill and people[k][0] == "m" for f, _, kids in couples for k in kids),
            any(f not in ill and m not in ill and k in ill and people[k][0] == "f" for f, m, kids in couples for k in kids),
            all((k in ill) == (m in ill) for _, m, kids in couples for k in kids))


WHEAT_PANELS = balanced("wheat_shades", tuple(WHEAT))
SIGHT_PANELS = balanced("sight_parents", tuple(SIGHT))
GOUT_PANELS = balanced("gout_crosses", tuple(GOUT))
FAMILY_PANELS = balanced("family_trees_four", tuple(FAMILIES))
ANTIGEN_PANELS = balanced("antigen_sugars", tuple(ANTIGENS))
