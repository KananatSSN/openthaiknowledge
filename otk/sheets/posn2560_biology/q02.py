"""Q2: which component is in plant cells but not animal cells? The paper offers
ribosome, gap junction, endoplasmic reticulum and plasmodesmata."""

PLANT = {"cell_wall", "chloroplast", "plasmodesma", "nucleus", "mitochondrion", "ribosome",
         "golgi", "er"}
ANIMAL = {"gap_junction", "nucleus", "mitochondrion", "ribosome", "golgi", "er"}
# The job each does, for the check: only walled, photosynthetic cells need the first three.
NEEDS_WALL_OR_LIGHT = {
    "cell_wall": True, "plasmodesma": True, "chloroplast": True, "gap_junction": False,
    "nucleus": False, "mitochondrion": False, "ribosome": False, "golgi": False, "er": False,
}


def solve(parts=("ribosome", "gap_junction", "er", "plasmodesma")):
    found = [i + 1 for i, part in enumerate(parts) if part in PLANT - ANIMAL]
    return found[0] if len(found) == 1 else None


def check(parts=("ribosome", "gap_junction", "er", "plasmodesma")):
    flags = [NEEDS_WALL_OR_LIGHT[part] for part in parts]
    return flags.index(True) + 1 if flags.count(True) == 1 else None


PARAMS = {"parts": ("ribosome", "gap_junction", "er", "plasmodesma")}
VARIANTS = [{"parts": ("chloroplast", "nucleus", "golgi", "mitochondrion")},
            {"parts": ("golgi", "cell_wall", "ribosome", "nucleus")},
            {"parts": ("mitochondrion", "ribosome", "plasmodesma", "golgi")}]
ANSWER = solve(**PARAMS)
