"""Q125: the lack of which hormone causes cramps and convulsions? PTH (ข). Blood calcium falls, and
nerves and muscles then fire too easily (tetany)."""

from otk.sets._support.hormone_diagrams import REMOVALS

REMOVED = {"PTH": "parathyroid",
           "insulin": "islets",
           "aldosterone": "adrenal_cortex",
           "thyroxine": "thyroid"}
# gland removed: (what is measured, does it end above the normal range?, below it?)
FACTS = {name: (what, values[-1] > usual[1], values[-1] < usual[0])
         for name, (what, _, usual, _, _, values) in REMOVALS.items()}


def solve(case="PTH", parts=("parathyroid", "islets", "adrenal_cortex", "thyroid")):
    return "ABCD"[parts.index(REMOVED[case])]


def check(case="PTH", parts=("parathyroid", "islets", "adrenal_cortex", "thyroid")):
    wanted = {"PTH": lambda f: f == ("Ca²⁺", False, True),
              "insulin": lambda f: f == ("glucose", True, False),
              "aldosterone": lambda f: f == ("Na⁺", False, True),
              "thyroxine": lambda f: f == ("T4", False, True)}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "PTH", "parts": ("parathyroid", "islets", "adrenal_cortex", "thyroid")}
VARIANTS = [{"case": c, "parts": ("adrenal_cortex", "parathyroid", "thyroid", "islets")}
            for c in REMOVED if c != "PTH"]
ANSWER = solve(**PARAMS)
