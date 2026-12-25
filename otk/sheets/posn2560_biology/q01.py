"""Q1: which structure is not wrapped in a lipid bilayer? The paper offers
nucleolus, vacuole, lysosome and nucleus; the nucleolus has no membrane."""

# How many lipid bilayers surround each structure.
BILAYERS = {"nucleolus": 0, "ribosome": 0, "centriole": 0, "vacuole": 1, "golgi": 1,
            "lysosome": 1, "nucleus": 2, "mitochondrion": 2}
# What the structure is made of or bounded by, recorded separately for the check.
MAKE_UP = {"nucleolus": "rRNA genes, rRNA and proteins", "ribosome": "rRNA and proteins",
           "centriole": "microtubules", "vacuole": "tonoplast around sap",
           "golgi": "membrane cisternae", "lysosome": "membrane around hydrolases",
           "nucleus": "envelope of two membranes", "mitochondrion": "outer and inner membranes"}


def solve(parts=("nucleolus", "vacuole", "lysosome", "nucleus")):
    found = [i + 1 for i, part in enumerate(parts) if BILAYERS[part] == 0]
    return found[0] if len(found) == 1 else None


def check(parts=("nucleolus", "vacuole", "lysosome", "nucleus")):
    membranous = ("membrane", "tonoplast")
    bare = {p for p in parts if not any(word in MAKE_UP[p] for word in membranous)}
    return parts.index(bare.pop()) + 1 if len(bare) == 1 else None


PARAMS = {"parts": ("nucleolus", "vacuole", "lysosome", "nucleus")}
VARIANTS = [{"parts": ("golgi", "ribosome", "nucleus", "mitochondrion")},
            {"parts": ("lysosome", "vacuole", "golgi", "centriole")},
            {"parts": ("mitochondrion", "lysosome", "nucleolus", "golgi")}]
ANSWER = solve(**PARAMS)
