"""Q60: which statement is right? Birds evolved from dinosaurs (ข). A baboon is a monkey,
not an ape; snakes are reptiles without legs; a lamprey is jawless and far from an eel.

The generator marks four points on a tree of vertebrates and asks where a trait arose."""

from otk.sets._support.diversity_diagrams import TRAIT_CLADES, VERTEBRATE_TREE, leaves

# Who has each trait, or had an ancestor with it.
HAVE = {"jaws": {"Eel", "Frog", "Baboon", "Snake", "Crocodile", "Bird"},
        "limbs": {"Frog", "Baboon", "Snake", "Crocodile", "Bird"},
        "amnion": {"Baboon", "Snake", "Crocodile", "Bird"}, "feathers": {"Bird"}}


def solve(trait="feathers", parts=("jaws", "limbs", "amnion", "feathers")):
    return parts.index(trait) + 1


def check(trait="feathers", parts=("jaws", "limbs", "amnion", "feathers")):
    """Go up the tree while one branch still holds every owner of the trait; match it to a mark."""
    node = VERTEBRATE_TREE
    while not isinstance(node, str):
        inside = [part for part in node if HAVE[trait] <= set(leaves(part))]
        if not inside:
            break
        node = inside[0]
    found = [i + 1 for i, part in enumerate(parts) if TRAIT_CLADES[part] == node]
    return found[0] if len(found) == 1 else None


PARAMS = {"trait": "feathers", "parts": ("jaws", "limbs", "amnion", "feathers")}
VARIANTS = [{"trait": t, "parts": ("amnion", "feathers", "jaws", "limbs")}
            for t in ("jaws", "limbs", "amnion")]
ANSWER = solve(**PARAMS)
