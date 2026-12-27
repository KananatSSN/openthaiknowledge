"""Q21: what do steroid drugs do to the stomach? They cut the prostaglandins that
keep mucus flowing, so mucus falls (2) and acid wounds the wall (3): option ง.

The generator asks which numbered cell of a gastric gland a drug, a lack or a
secretion concerns."""

CELL_FOR = {"steroid": "mucous", "proton pump inhibitor": "parietal", "b12 anaemia": "parietal",
            "pepsinogen": "chief", "gastrin": "g_cell"}
# What each cell releases, and the substance each case turns on, for the check.
RELEASES = {"mucous": {"mucus", "bicarbonate"}, "parietal": {"HCl", "intrinsic factor"},
            "chief": {"pepsinogen"}, "g_cell": {"gastrin"}}
SUBSTANCE = {"steroid": "mucus", "proton pump inhibitor": "HCl", "b12 anaemia": "intrinsic factor",
             "pepsinogen": "pepsinogen", "gastrin": "gastrin"}


def solve(case="steroid", parts=("mucous", "parietal", "chief", "g_cell")):
    return parts.index(CELL_FOR[case]) + 1


def check(case="steroid", parts=("mucous", "parietal", "chief", "g_cell")):
    found = [i + 1 for i, part in enumerate(parts) if SUBSTANCE[case] in RELEASES[part]]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "steroid", "parts": ("mucous", "parietal", "chief", "g_cell")}
VARIANTS = [{"case": c, "parts": ("g_cell", "chief", "mucous", "parietal")}
            for c in CELL_FOR if c != "steroid"]
ANSWER = solve(**PARAMS)
