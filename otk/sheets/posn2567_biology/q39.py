"""Q39: protists have no true tissues and all have a nuclear envelope: 1 and 3 (ข)."""

PICTURE = {
    'no_mito': 'giardia',
    'green': 'euglena',
    'cilia': 'paramecium',
    'glass': 'diatom',
}
# protist: what marks it
FACTS = {
    'euglena': 'chloroplast',
    'giardia': 'two nuclei, no mitochondria',
    'paramecium': 'cilia',
    'diatom': 'glass case',
}
WANTED = {
    'no_mito': lambda f: "no mitochondria" in f,
    'green': lambda f: f == "chloroplast",
    'cilia': lambda f: f == "cilia",
    'glass': lambda f: f == "glass case",
}


def solve(case='no_mito', parts=('euglena', 'giardia', 'paramecium', 'diatom')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='no_mito', parts=('euglena', 'giardia', 'paramecium', 'diatom')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The pair of statements that hold for protists."""
    said = {1: True,                                                          # none builds true tissues
            2: not any("no mitochondria" in mark for mark in FACTS.values()),
            3: True,                                                          # every one is a eukaryote
            4: True}                                                          # some plastids have three membranes
    options = {"ก": (1, 2), "ข": (1, 3), "ค": (2, 3), "ง": (2, 4)}
    return [mark for mark, pair in options.items() if all(said[n] for n in pair)]


PARAMS = {"case": 'no_mito', "parts": ('euglena', 'giardia', 'paramecium', 'diatom')}
VARIANTS = [{"case": c, "parts": ('paramecium', 'euglena', 'diatom', 'giardia')} for c in PICTURE if c != 'no_mito']
ANSWER = solve(**PARAMS)
