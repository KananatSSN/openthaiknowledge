"""Q71: which tissue has no part in thickening a root in secondary growth? The apical
meristem (ง). It lengthens the root; the cambia, also called lateral or secondary
meristems, thicken it."""

TISSUE = {"lengthens": "apical_meristem",
          "makes wood": "vascular_cambium",
          "makes cork": "cork_cambium",
          "protects the tip": "root_cap"}
# tissue: (divides?, adds to length or width, makes)
FACTS = {"apical_meristem": (True, "length", "all primary tissues"),
         "vascular_cambium": (True, "width", "secondary xylem and phloem"), "cork_cambium": (True, "width", "cork"),
         "root_cap": (False, None, "slime")}


def solve(case="lengthens", parts=("apical_meristem", "vascular_cambium", "cork_cambium", "root_cap")):
    return parts.index(TISSUE[case]) + 1


def check(case="lengthens", parts=("apical_meristem", "vascular_cambium", "cork_cambium", "root_cap")):
    wanted = {"lengthens": lambda f: f[1] == "length",
              "makes wood": lambda f: "xylem" in f[2],
              "makes cork": lambda f: f[2] == "cork",
              "protects the tip": lambda f: not f[0]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "lengthens", "parts": ("apical_meristem", "vascular_cambium", "cork_cambium", "root_cap")}
VARIANTS = [{"case": c, "parts": ("cork_cambium", "apical_meristem", "root_cap", "vascular_cambium")}
            for c in TISSUE if c != "lengthens"]
ANSWER = solve(**PARAMS)
