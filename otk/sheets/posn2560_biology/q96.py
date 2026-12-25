"""Q96: how do Rhizobium and plants of the bean family live together? In mutualism (ก): the plant
gets nitrogen compounds and the bacteria get sugar."""

PAIR = {"mutualism": "nodules",
        "commensalism": "orchid",
        "parasitism": "dodder",
        "competition": "crowding"}
# pair: effect on each of the two
FACTS = {"nodules": (1, 1), "orchid": (1, 0), "dodder": (1, -1), "crowding": (-1, -1)}


def solve(case="mutualism", parts=("nodules", "orchid", "dodder", "crowding")):
    return "ABCD"[parts.index(PAIR[case])]


def check(case="mutualism", parts=("nodules", "orchid", "dodder", "crowding")):
    wanted = {"mutualism": lambda f: f == (1, 1),
              "commensalism": lambda f: sorted(f) == [0, 1],
              "parasitism": lambda f: sorted(f) == [-1, 1],
              "competition": lambda f: f == (-1, -1)}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "mutualism", "parts": ("nodules", "orchid", "dodder", "crowding")}
VARIANTS = [{"case": c, "parts": ("dodder", "nodules", "crowding", "orchid")}
            for c in PAIR if c != "mutualism"]
ANSWER = solve(**PARAMS)
