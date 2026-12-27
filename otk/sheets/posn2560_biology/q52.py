"""Q52: what must an organism have to be grouped with the cyanobacteria? No bounded
nucleus (3), and chlorophyll (4): option ค.

The generator shows four cells and asks for one by those two features."""

CELL = {(True, False): "cyanobacterium", (False, False): "bacterium", (True, True): "alga",
        (False, True): "yeast"}
# What can be seen in each drawing.
SEEN = {"cyanobacterium": {"green membranes", "loose DNA"}, "bacterium": {"loose DNA", "flagella"},
        "alga": {"chloroplast", "nucleus"}, "yeast": {"nucleus", "vacuole", "bud"}}


def solve(chlorophyll=True, nucleus=False, parts=("cyanobacterium", "bacterium", "alga", "yeast")):
    return "ABCD"[parts.index(CELL[chlorophyll, nucleus])]


def check(chlorophyll=True, nucleus=False, parts=("cyanobacterium", "bacterium", "alga", "yeast")):
    found = [letter for letter, part in zip("ABCD", parts)
             if bool(SEEN[part] & {"green membranes", "chloroplast"}) == chlorophyll
             and ("nucleus" in SEEN[part]) == nucleus]
    return found[0] if len(found) == 1 else None


PARAMS = {"chlorophyll": True, "nucleus": False,
          "parts": ("cyanobacterium", "bacterium", "alga", "yeast")}
VARIANTS = [{"chlorophyll": a, "nucleus": b, "parts": ("yeast", "alga", "cyanobacterium", "bacterium")}
            for a, b in ((False, False), (True, True), (False, True))]
ANSWER = solve(**PARAMS)
