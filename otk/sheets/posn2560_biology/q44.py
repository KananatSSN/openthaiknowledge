"""Q44: why can a cuttlefish react so fast? It has a central nervous system with large
ganglia (ก).

The generator shows four animals' nervous systems and asks which fits a description."""

FITS = {"no centre": "hydra", "ring": "starfish", "ladder": "planarian", "large ganglia": "squid"}
# animal: (has ganglia at the front?, nerves run as, moves fast?)
FACTS = {"hydra": (False, "net", False), "starfish": (False, "ring and spokes", False),
         "planarian": (True, "two cords with rungs", False), "squid": (True, "giant axons", True)}


def solve(case="large ganglia", parts=("hydra", "starfish", "planarian", "squid")):
    return "ABCD"[parts.index(FITS[case])]


def check(case="large ganglia", parts=("hydra", "starfish", "planarian", "squid")):
    wanted = {"no centre": lambda f: f[1] == "net", "ring": lambda f: "ring" in f[1],
              "ladder": lambda f: "rungs" in f[1], "large ganglia": lambda f: f[0] and f[2]}[case]
    found = [letter for letter, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "large ganglia", "parts": ("hydra", "starfish", "planarian", "squid")}
VARIANTS = [{"case": c, "parts": ("squid", "planarian", "hydra", "starfish")}
            for c in FITS if c != "large ganglia"]
ANSWER = solve(**PARAMS)
