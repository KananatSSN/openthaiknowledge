"""Q95: at which stage do the germ layers form? The gastrula (ค), when cells move inwards."""

STAGE = {"germ layers": "gastrula",
         "solid ball": "morula",
         "hollow ball": "blastula",
         "one cell": "zygote"}
# stage: (more than one cell?, fluid-filled hollow?, germ layers)
FACTS = {"zygote": (False, False, 0), "morula": (True, False, 0), "blastula": (True, True, 0),
         "gastrula": (True, True, 3)}


def solve(case="germ layers", parts=("zygote", "morula", "blastula", "gastrula")):
    return "ABCD"[parts.index(STAGE[case])]


def check(case="germ layers", parts=("zygote", "morula", "blastula", "gastrula")):
    wanted = {"germ layers": lambda f: f[2] == 3,
              "solid ball": lambda f: f[0] and not f[1],
              "hollow ball": lambda f: f[1] and not f[2],
              "one cell": lambda f: not f[0]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "germ layers", "parts": ("zygote", "morula", "blastula", "gastrula")}
VARIANTS = [{"case": c, "parts": ("blastula", "zygote", "gastrula", "morula")}
            for c in STAGE if c != "germ layers"]
ANSWER = solve(**PARAMS)
