"""What the fly-chromosome, fly-parent, blood-group, island-bird and gene-pool plates show.

Drawn by ``otk.pictures.kinship_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from itertools import product

from .molecule_diagrams import balanced

#: Two genes of a fly: (chromosome, place) each; the X is chromosome 1.
GENES = {"sex_linked": ((1, 33), (3, 71)), "apart": ((2, 67), (3, 26)), "close": ((2, 48), (2, 54)), "far": ((3, 1), (3, 100))}
#: Homozygous parents: body G (grey) or g (ebony), eyes R (red) or r (purple).
PARENTS = {"coupled": ("GR", "gr"), "crossed": ("Gr", "gR"), "body_only": ("GR", "gR"), "eyes_only": ("GR", "Gr")}
#: Blood groups of two parents.
BLOOD = {"eight": ("A+", "B+"), "three": ("AB-", "AB-"), "four": ("O+", "B+"), "one": ("O-", "O-")}
ISLANDS = {"no_young": "no chicks", "sterile": "young cannot breed", "fertile": "young breed", "colours": "differ a little, still pair"}
#: What happens to beetles: does the gene pool change, and how.
POOLS = {"leaving": (True, "moves"), "chance": (True, "dies by chance"), "choosing": (True, "chosen as mates"), "skin": (False, "skin cell mutates")}


def like_a_parent(name: str) -> int:
    """Sixteenths of F2 that look like one of the first two parents, genes on different chromosomes."""
    first, second = PARENTS[name]
    gametes = [a + b for a, b in product(first[0] + second[0], first[1] + second[1])]

    def look(one: str, other: str) -> str:
        return ("G" if "G" in one[0] + other[0] else "g") + ("R" if "R" in one[1] + other[1] else "r")
    return sum(look(one, other) in (first, second) for one in gametes for other in gametes)


def blood_kinds(name: str) -> int:
    """The most kinds of blood group the children can have."""
    genes = {"A": ("AA", "AO"), "B": ("BB", "BO"), "AB": ("AB",), "O": ("OO",)}
    mother, father = BLOOD[name]

    def gives(group: str) -> tuple[set[str], set[str]]:
        return set("".join(genes[group[:-1]])), {"+", "-"} if group[-1] == "+" else {"-"}
    (m, m_rh), (f, f_rh) = gives(mother), gives(father)
    found = {"".join(sorted(set(a + b) - {"O"})) or "O" for a in m for b in f}
    return len(found) * len({"+" if "+" in a + b else "-" for a in m_rh for b in f_rh})


GENE_PANELS = balanced("fly_gene_pairs", tuple(GENES))
PARENT_PANELS = balanced("fly_parent_pairs", tuple(PARENTS))
BLOOD_PANELS = balanced("blood_group_parents", tuple(BLOOD))
ISLAND_PANELS = balanced("island_birds", tuple(ISLANDS))
POOL_PANELS = balanced("gene_pool_changes", tuple(POOLS))
