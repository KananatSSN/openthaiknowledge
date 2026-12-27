"""Q36: which statement about wood is right? Bark does not come from the cork cambium
alone (ค): it includes the phloem made by the vascular cambium. Heartwood no longer
carries water, and some stems also lengthen from meristems at their nodes.

The generator numbers the layers of a cut log."""

LAYER = {"carries water": "sapwood", "no longer carries water": "heartwood",
         "makes wood and phloem": "cambium", "carries sugar": "phloem"}
# From the bark inwards: (tissue, still working?)
INWARDS = (("phloem", "phloem", True), ("cambium", "meristem", True), ("sapwood", "xylem", True),
           ("heartwood", "xylem", False))


def solve(case="carries water", parts=("phloem", "cambium", "sapwood", "heartwood")):
    return parts.index(LAYER[case]) + 1


def check(case="carries water", parts=("phloem", "cambium", "sapwood", "heartwood")):
    """The tissue says what a layer can do, and its place says whether it still does it."""
    wanted = {"carries water": ("xylem", True), "no longer carries water": ("xylem", False),
              "makes wood and phloem": ("meristem", True), "carries sugar": ("phloem", True)}[case]
    found = [name for name, *facts in INWARDS if tuple(facts) == wanted]
    return parts.index(found[0]) + 1 if len(found) == 1 else None


PARAMS = {"case": "carries water", "parts": ("phloem", "cambium", "sapwood", "heartwood")}
VARIANTS = [{"case": c, "parts": ("heartwood", "phloem", "cambium", "sapwood")}
            for c in LAYER if c != "carries water"]
ANSWER = solve(**PARAMS)
