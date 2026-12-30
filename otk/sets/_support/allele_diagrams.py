"""What the blood-allele, mixed-flower, tall-and-pink, virus and shifting-allele plates show.

Drawn by ``otk.pictures.allele_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Blood groups: the two alleles a person carries.
BLOOD = {"both": ("A", "B"), "hidden": ("A", "i"), "none": ("i", "i"), "twin": ("B", "B")}
#: Flowers: (one parent, the other, their young).
FLOWERS = {"blend": ("red", "white", "pink"), "cover": ("red", "white", "red"), "patch": ("red", "white", "red and white patches"), "team": ("white", "white", "purple")}
#: Young of two Tt Rr plants: (height, flower), with pink the blend of red and white.
YOUNG = {"parent": ("tall", "pink"), "red": ("tall", "red"), "shortpink": ("short", "pink"), "rare": ("short", "white")}
#: Viruses: (genetic material, how it is made up).
VIRUSES = {"corona": ("RNA", "one strand in a spiky ball"), "flu": ("RNA", "eight pieces in a spiky ball"), "phage": ("DNA", "double strand in a head with legs"), "hiv": ("RNA", "two strands with an enzyme that makes DNA")}
#: Beetles: what changed the share of alleles.
SHIFTS = {"river": "a barrier splits the group", "bird": "hunters take the easily seen", "newcomer": "newcomers bring their alleles", "crash": "a chance disaster spares a few"}

BLOOD_PANELS = balanced("abo_allele_pairs", tuple(BLOOD))
FLOWER_PANELS = balanced("four_mixed_offspring", tuple(FLOWERS))
YOUNG_PANELS = balanced("tall_pink_offspring", tuple(YOUNG))
VIRUS_PANELS = balanced("four_virus_kinds", tuple(VIRUSES))
SHIFT_PANELS = balanced("four_ways_alleles_shift", tuple(SHIFTS))
