"""Q112: which is not a limit of Mendel's laws? That they cannot explain genes in the nucleus (ค):
those are the genes they do explain. Genes in mitochondria, chloroplasts and bacteria are not
sorted by meiosis."""

PLACE = {"follows Mendel": "nucleus",
         "organelle for respiration": "mitochondrion",
         "organelle for photosynthesis": "chloroplast",
         "no meiosis at all": "bacterium"}
# place: (in a cell with meiosis?, chromosomes in pairs?, job of the organelle)
FACTS = {"nucleus": (True, True, None), "mitochondrion": (True, False, "respiration"),
         "chloroplast": (True, False, "photosynthesis"), "bacterium": (False, False, None)}


def solve(case="follows Mendel", parts=("nucleus", "mitochondrion", "chloroplast", "bacterium")):
    return parts.index(PLACE[case]) + 1


def check(case="follows Mendel", parts=("nucleus", "mitochondrion", "chloroplast", "bacterium")):
    wanted = {"follows Mendel": lambda f: f[0] and f[1],
              "organelle for respiration": lambda f: f[2] == "respiration",
              "organelle for photosynthesis": lambda f: f[2] == "photosynthesis",
              "no meiosis at all": lambda f: not f[0]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "follows Mendel", "parts": ("nucleus", "mitochondrion", "chloroplast", "bacterium")}
VARIANTS = [{"case": c, "parts": ("chloroplast", "nucleus", "bacterium", "mitochondrion")}
            for c in PLACE if c != "follows Mendel"]
ANSWER = solve(**PARAMS)
