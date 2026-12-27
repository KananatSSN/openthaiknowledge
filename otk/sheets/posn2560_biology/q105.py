"""Q105: which statement about animal behaviour is right? Learning is a change in behaviour that
comes from experience (ข). Young birds also imprint on things other than parents, a toad that
avoids stinging insects has not habituated, and inborn behaviour still varies."""

SCENE = {"imprinting": "ducklings",
         "habituation": "scarecrow",
         "learns from harm": "toad",
         "inborn": "web"}
# scene: (learned?, only possible soon after hatching?, response that is lost or gained)
FACTS = {"ducklings": (True, True, "gained"), "scarecrow": (True, False, "fear lost"),
         "toad": (True, False, "avoidance gained"), "web": (False, False, None)}


def solve(case="imprinting", parts=("ducklings", "scarecrow", "toad", "web")):
    return "ABCD"[parts.index(SCENE[case])]


def check(case="imprinting", parts=("ducklings", "scarecrow", "toad", "web")):
    wanted = {"imprinting": lambda f: f[1],
              "habituation": lambda f: f[2] == "fear lost",
              "learns from harm": lambda f: f[2] == "avoidance gained",
              "inborn": lambda f: not f[0]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "imprinting", "parts": ("ducklings", "scarecrow", "toad", "web")}
VARIANTS = [{"case": c, "parts": ("toad", "ducklings", "web", "scarecrow")}
            for c in SCENE if c != "imprinting"]
ANSWER = solve(**PARAMS)
