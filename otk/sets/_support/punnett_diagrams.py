"""What the marble-bag, one-gene, pea-tray, sixty-four and pollen plates show.

Drawn by ``otk.pictures.punnett_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Twelve egg cells drawn from each bag: (with T, with t).
BAGS = {"tall": (12, 0), "mixed": (6, 6), "short": (0, 12), "pooled": (9, 3)}
#: One gene at a time: (father, mother).
SQUARES = {"fixed": ("aa", "AA"), "half": ("Bb", "bb"), "never": ("DD", "Dd"), "three": ("Ee", "Ee")}
#: Sixteen peas: (yellow round, yellow wrinkled, green round, green wrinkled).
TRAYS = {"selfed": (9, 3, 3, 1), "tested": (4, 4, 4, 4), "one_gene": (12, 4, 0, 0), "first": (16, 0, 0, 0)}
#: Squares of sixty-four marked when two TtPpRr plants are crossed.
MARKED = {"new_pure": 7, "old_pure": 1, "old_look": 27, "new_look": 37}
GRAINS = {"free": ("TR", "Tr", "tR", "tr"), "tied": ("TR", "tr"), "half_pure": ("TR", "Tr"), "pure": ("TR",)}

BAG_PANELS = balanced("gamete_marble_bags", tuple(BAGS))
SQUARE_PANELS = balanced("one_gene_squares", tuple(SQUARES))
TRAY_PANELS = balanced("trays_of_sixteen_peas", tuple(TRAYS))
MARKED_PANELS = balanced("sixty_four_squares", tuple(MARKED))
GRAIN_PANELS = balanced("pollen_grain_types", tuple(GRAINS))
