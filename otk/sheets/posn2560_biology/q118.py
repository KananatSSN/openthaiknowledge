"""Q118: which statement about evolution is wrong? That molecular evolution runs at an uneven rate
for each protein (ข). For any one protein the rate is roughly steady, which is why it can
serve as a molecular clock."""

EVIDENCE = {"analogous": "two_wings",
            "homologous": "limb_bones",
            "embryology": "embryos",
            "radiometric dating": "decay"}
# evidence: (same job?, same inherited plan?, what is compared)
FACTS = {"two_wings": (True, False, "adults"), "limb_bones": (False, True, "adults"),
         "embryos": (False, True, "embryos"), "decay": (None, None, "isotopes")}


def solve(case="analogous", parts=("two_wings", "limb_bones", "embryos", "decay")):
    return "ABCD"[parts.index(EVIDENCE[case])]


def check(case="analogous", parts=("two_wings", "limb_bones", "embryos", "decay")):
    wanted = {"analogous": lambda f: f[0] and not f[1],
              "homologous": lambda f: f[1] and f[2] == "adults",
              "embryology": lambda f: f[2] == "embryos",
              "radiometric dating": lambda f: f[2] == "isotopes"}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "analogous", "parts": ("two_wings", "limb_bones", "embryos", "decay")}
VARIANTS = [{"case": c, "parts": ("embryos", "two_wings", "decay", "limb_bones")}
            for c in EVIDENCE if c != "analogous"]
ANSWER = solve(**PARAMS)
