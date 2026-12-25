"""Q37: which statement about plant structure is right? In some plants the leaf's
bundles are wrapped in a bundle sheath (ค). Some monocots do thicken, and it is the
monocot root that has more arms of xylem.

The generator shows four cross-sections and asks for one of them."""

# section: (xylem and phloem lie, bundles or arms scattered / ringed / star, pith)
LOOKS = {"dicot_root": ("alternate", "star", False), "monocot_root": ("alternate", "ring", True),
         "dicot_stem": ("same bundle", "ring", True),
         "monocot_stem": ("same bundle", "scattered", False)}


def solve(section="monocot_root", parts=("dicot_root", "monocot_root", "dicot_stem", "monocot_stem")):
    return "ABCD"[parts.index(section)]


def check(section="monocot_root", parts=("dicot_root", "monocot_root", "dicot_stem", "monocot_stem")):
    """Tell root from stem by how xylem meets phloem, then the class by the pattern."""
    group, organ = section.split("_")
    meets = {"root": "alternate", "stem": "same bundle"}[organ]
    pattern = {("dicot", "root"): "star", ("monocot", "root"): "ring", ("dicot", "stem"): "ring",
               ("monocot", "stem"): "scattered"}[group, organ]
    found = [letter for letter, part in zip("ABCD", parts) if LOOKS[part][:2] == (meets, pattern)]
    return found[0] if len(found) == 1 else None


PARAMS = {"section": "monocot_root",
          "parts": ("dicot_root", "monocot_root", "dicot_stem", "monocot_stem")}
VARIANTS = [{"section": s, "parts": ("monocot_stem", "dicot_stem", "dicot_root", "monocot_root")}
            for s in LOOKS if s != "monocot_root"]
ANSWER = solve(**PARAMS)
