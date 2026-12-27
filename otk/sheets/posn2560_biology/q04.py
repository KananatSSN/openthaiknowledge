"""Q4: put four pictures of meiosis in order.

The page's pictures were read as A: condensed, unpaired chromosomes in a haploid
nucleus (prophase II); B: paired homologues (metaphase I); C: long thin threads
in the nucleus (early prophase I); D: single chromosomes in line (metaphase II).
That gives C, B, A, D, the paper's option ค.
"""

ORDER = ("early_prophase1", "prophase1", "metaphase1", "anaphase1", "prophase2", "metaphase2",
         "anaphase2", "telophase2")
# (cells, homologues together in one cell, sister chromatids joined, progress in the division)
SEEN = {"early_prophase1": (1, True, True, 0), "prophase1": (1, True, True, 1),
        "metaphase1": (1, True, True, 2), "anaphase1": (1, True, True, 3),
        "prophase2": (2, False, True, 1), "metaphase2": (2, False, True, 2),
        "anaphase2": (2, False, False, 3), "telophase2": (4, False, False, 4)}


def solve(stages=("prophase2", "metaphase1", "early_prophase1", "metaphase2")):
    ranked = sorted(range(len(stages)), key=lambda i: ORDER.index(stages[i]))
    return "".join("ABCD"[i] for i in ranked)


def check(stages=("prophase2", "metaphase1", "early_prophase1", "metaphase2")):
    """Order by what is visible: cells multiply, homologues part, then sisters part."""
    def key(i):
        cells, homologues, sisters, progress = SEEN[stages[i]]
        return cells, not homologues, not sisters, progress
    return "".join("ABCD"[i] for i in sorted(range(len(stages)), key=key))


PARAMS = {"stages": ("prophase2", "metaphase1", "early_prophase1", "metaphase2")}
VARIANTS = [{"stages": ("anaphase2", "metaphase1", "telophase2", "prophase1")},
            {"stages": ("metaphase2", "anaphase1", "metaphase1", "telophase2")},
            {"stages": ("anaphase1", "prophase1", "anaphase2", "metaphase2")}]
ANSWER = solve(**PARAMS)
