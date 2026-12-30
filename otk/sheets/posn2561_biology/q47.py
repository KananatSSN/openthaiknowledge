"""Q47: only the jellyfish is paired with its own phylum, Cnidaria (ง)."""

PICTURE = {
    'cnidaria': 'jelly',
    'annelida': 'bristle',
    'nematoda': 'smooth',
    'echino': 'spiny',
}
# animal: phylum
FACTS = {
    'jelly': 'Cnidaria',
    'bristle': 'Annelida',
    'smooth': 'Nematoda',
    'spiny': 'Echinodermata',
}
WANTED = {
    'cnidaria': lambda f: f == "Cnidaria",
    'annelida': lambda f: f == "Annelida",
    'nematoda': lambda f: f == "Nematoda",
    'echino': lambda f: f == "Echinodermata",
}


def solve(case='cnidaria', parts=('jelly', 'bristle', 'smooth', 'spiny')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cnidaria', parts=('jelly', 'bristle', 'smooth', 'spiny')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The true pair of phylum and animal."""
    pairs = {"ก": ("Echinodermata", "Cnidaria"), "ข": ("Nematoda", FACTS["bristle"]), "ค": ("Annelida", FACTS["smooth"]), "ง": ("Cnidaria", FACTS["jelly"])}  # a sea anemone is a cnidarian
    return [mark for mark, (said, real) in pairs.items() if said == real]


PARAMS = {"case": 'cnidaria', "parts": ('jelly', 'bristle', 'smooth', 'spiny')}
VARIANTS = [{"case": c, "parts": ('smooth', 'jelly', 'spiny', 'bristle')} for c in PICTURE if c != 'cnidaria']
ANSWER = solve(**PARAMS)
