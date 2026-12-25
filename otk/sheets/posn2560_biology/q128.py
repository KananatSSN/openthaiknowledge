"""Q128: in which living thing is dynein found? Paramecium (ข), whose cilia are moved by it.

Paper problem: dynein also carries loads inside the cells of most animals, and earthworms have
some ciliated cells, so ค could be argued. ข is the intended answer."""

PART = {"dynein": "dynein_arm",
        "doublets": "outer_doublet",
        "central pair": "central_pair",
        "membrane": "membrane"}
# part: (made of, how many in one cilium)
FACTS = {"dynein_arm": ("dynein", 18), "outer_doublet": ("tubulin", 9), "central_pair": ("tubulin", 1),
         "membrane": ("lipid", 1)}


def solve(case="dynein", parts=("dynein_arm", "outer_doublet", "central_pair", "membrane")):
    return parts.index(PART[case]) + 1


def check(case="dynein", parts=("dynein_arm", "outer_doublet", "central_pair", "membrane")):
    wanted = {"dynein": lambda f: f[0] == "dynein",
              "doublets": lambda f: f == ("tubulin", 9),
              "central pair": lambda f: f == ("tubulin", 1),
              "membrane": lambda f: f[0] == "lipid"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "dynein", "parts": ("dynein_arm", "outer_doublet", "central_pair", "membrane")}
VARIANTS = [{"case": c, "parts": ("central_pair", "dynein_arm", "membrane", "outer_doublet")}
            for c in PART if c != "dynein"]
ANSWER = solve(**PARAMS)
