"""Q107: which statement about Mendel's experiments is wrong? That each trait he studied had more
than two forms (ค). Each of his seven traits had exactly two, such as tall and short.

The generator turns to how a plant that pollinates itself is crossed by hand."""

STEP = {"stops selfing": "cut_anthers",
        "brings the father's genes": "brush_pollen",
        "keeps strays out": "cover_flower",
        "holds the F1": "ripe_pod"}
# step: (order, what it does with pollen)
FACTS = {"cut_anthers": (1, "removes its own"), "brush_pollen": (2, "adds chosen"),
         "cover_flower": (3, "blocks other"), "ripe_pod": (4, None)}


def solve(case="stops selfing", parts=("cut_anthers", "brush_pollen", "cover_flower", "ripe_pod")):
    return "ABCD"[parts.index(STEP[case])]


def check(case="stops selfing", parts=("cut_anthers", "brush_pollen", "cover_flower", "ripe_pod")):
    wanted = {"stops selfing": lambda f: f[1] == "removes its own",
              "brings the father's genes": lambda f: f[1] == "adds chosen",
              "keeps strays out": lambda f: f[1] == "blocks other",
              "holds the F1": lambda f: f[0] == max(order for order, _ in FACTS.values())}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "stops selfing", "parts": ("cut_anthers", "brush_pollen", "cover_flower", "ripe_pod")}
VARIANTS = [{"case": c, "parts": ("cover_flower", "cut_anthers", "ripe_pod", "brush_pollen")}
            for c in STEP if c != "stops selfing"]
ANSWER = solve(**PARAMS)
