"""Q94: what does a mammal's placenta do for the embryo? It passes on food, exchanges gases and
removes waste: all three (ง).

The generator asks which part of a placenta does each job."""

PART = {"brings food and oxygen": "umbilical_vein",
        "takes waste away": "umbilical_artery",
        "exchange surface": "villus_wall",
        "mother's blood": "maternal_pool"}
# part: (whose blood it holds, where that blood is going)
FACTS = {"umbilical_vein": ("embryo", "to the embryo"), "umbilical_artery": ("embryo", "to the placenta"),
         "maternal_pool": ("mother", None), "villus_wall": (None, None)}


def solve(case="brings food and oxygen", parts=("umbilical_vein", "umbilical_artery", "maternal_pool", "villus_wall")):
    return parts.index(PART[case]) + 1


def check(case="brings food and oxygen", parts=("umbilical_vein", "umbilical_artery", "maternal_pool", "villus_wall")):
    wanted = {"brings food and oxygen": lambda f: f[1] == "to the embryo",
              "takes waste away": lambda f: f[1] == "to the placenta",
              "exchange surface": lambda f: f[0] is None,
              "mother's blood": lambda f: f[0] == "mother"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "brings food and oxygen", "parts": ("umbilical_vein", "umbilical_artery", "maternal_pool", "villus_wall")}
VARIANTS = [{"case": c, "parts": ("maternal_pool", "umbilical_vein", "villus_wall", "umbilical_artery")}
            for c in PART if c != "brings food and oxygen"]
ANSWER = solve(**PARAMS)
