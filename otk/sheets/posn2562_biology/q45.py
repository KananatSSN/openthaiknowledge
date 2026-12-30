"""Q45: molluscs and ringed worms share a trochophore; echinoderms and chordates are deuterostomes (ค)."""

PICTURE = {
    'trochophore': 'trochophore',
    'nauplius': 'nauplius',
    'pluteus': 'pluteus',
    'planula': 'planula',
}
# larva: (phylum, mark)
FACTS = {
    'trochophore': ('Annelida', 'belt of hairs round the middle'),
    'nauplius': ('Arthropoda', 'three pairs of jointed legs, sheds its skin'),
    'pluteus': ('Echinodermata', 'long arms on thin rods'),
    'planula': ('Cnidaria', 'solid oval covered in hairs, no gut'),
}
WANTED = {
    'trochophore': lambda f: "belt" in f[1],
    'nauplius': lambda f: "jointed" in f[1],
    'pluteus': lambda f: f[0] == "Echinodermata",
    'planula': lambda f: "no gut" in f[1],
}


def solve(case='trochophore', parts=('trochophore', 'nauplius', 'pluteus', 'planula')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='trochophore', parts=('trochophore', 'nauplius', 'pluteus', 'planula')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Fill A, B, C and D of the tree."""
    tree = {"A": "trochophore", "B": "deuterostome", "C": "Nematoda", "D": "Echinodermata"}
    assert FACTS["trochophore"][0] == "Annelida" and FACTS["pluteus"][0] == tree["D"]
    rows = {"ก": ("flat body", "protostome", "Echinodermata", "Nematoda"), "ข": ("segments", "deuterostome", "Nematoda", "Echinodermata"),
            "ค": ("trochophore", "deuterostome", "Nematoda", "Echinodermata"), "ง": ("moulting", "protostome", "Echinodermata", "Nematoda")}
    return [mark for mark, row in rows.items() if row == tuple(tree.values())]


PARAMS = {"case": 'trochophore', "parts": ('trochophore', 'nauplius', 'pluteus', 'planula')}
VARIANTS = [{"case": c, "parts": ('pluteus', 'trochophore', 'planula', 'nauplius')} for c in PICTURE if c != 'trochophore']
ANSWER = solve(**PARAMS)
