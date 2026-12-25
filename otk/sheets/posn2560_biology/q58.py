"""Q58: which animal is the closest relative of a sea cucumber? The sea squirt (ข): it is
a chordate, and echinoderms and chordates share a branch. Leech, razor clam and ragworm
stand on the other one.

The generator asks the same of other animals, with a tree of the phyla to read."""

from otk.sets._support.diversity_diagrams import ANIMAL_TREE, leaves

PHYLUM = {"sea_cucumber": "Echinodermata", "starfish": "Echinodermata", "sea_squirt": "Chordata",
          "seahorse": "Chordata", "leech": "Annelida", "ragworm": "Annelida", "razor_clam": "Mollusca",
          "squid": "Mollusca", "barnacle": "Arthropoda", "shrimp": "Arthropoda", "jellyfish": "Cnidaria",
          "sponge": "Porifera"}


def _smallest(tree, wanted):
    """How many phyla the smallest branch holding all of ``wanted`` has."""
    if not isinstance(tree, str):
        for part in tree:
            if wanted <= set(leaves(part)):
                return _smallest(part, wanted)
    return len(leaves(tree))


def solve(animal="sea_cucumber", others=("leech", "sea_squirt", "razor_clam", "ragworm")):
    sizes = [_smallest(ANIMAL_TREE, {PHYLUM[animal], PHYLUM[other]}) for other in others]
    return sizes.index(min(sizes)) + 1 if sizes.count(min(sizes)) == 1 else None


def _route(phylum, tree=ANIMAL_TREE):
    """The turns taken from the root to a phylum."""
    if isinstance(tree, str):
        return "" if tree == phylum else None
    for turn, part in enumerate(tree):
        rest = _route(phylum, part)
        if rest is not None:
            return str(turn) + rest
    return None


def check(animal="sea_cucumber", others=("leech", "sea_squirt", "razor_clam", "ragworm")):
    """Count the turns two animals share on the way up from the root."""
    own, shared = _route(PHYLUM[animal]) + "!", []
    for other in others:
        route, n = _route(PHYLUM[other]) + "!", 0
        while n < min(len(own), len(route)) and own[n] == route[n]:
            n += 1
        shared.append(n)
    return shared.index(max(shared)) + 1 if shared.count(max(shared)) == 1 else None


PARAMS = {"animal": "sea_cucumber", "others": ("leech", "sea_squirt", "razor_clam", "ragworm")}
VARIANTS = [{"animal": "squid", "others": ("shrimp", "seahorse", "leech", "jellyfish")},
            {"animal": "barnacle", "others": ("razor_clam", "shrimp", "starfish", "sponge")},
            {"animal": "jellyfish", "others": ("sponge", "ragworm")}]
ANSWER = solve(**PARAMS)
