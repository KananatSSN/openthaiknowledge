"""Q31: which statement about plant movement is wrong? That a pulvinus answers touch
in a direction set by the stimulus (ง): it is a turgor movement with no such direction.

The generator shows four movements and asks which one a description fits."""

SHOWS = {"nastic": "mimosa", "turgor": "mimosa", "touch growth": "tendril",
         "towards light": "shoot", "with gravity": "root"}
# movement: (stimulus, direction set by the stimulus?, how it moves)
FACTS = {"shoot": ("light", True, "growth"), "root": ("gravity", True, "growth"),
         "tendril": ("touch", True, "growth"), "mimosa": ("touch", False, "turgor")}


def solve(case="nastic", parts=("shoot", "root", "tendril", "mimosa")):
    return "ABCD"[parts.index(SHOWS[case])]


def check(case="nastic", parts=("shoot", "root", "tendril", "mimosa")):
    wanted = {"nastic": lambda f: not f[1], "turgor": lambda f: f[2] == "turgor",
              "touch growth": lambda f: f[0] == "touch" and f[2] == "growth",
              "towards light": lambda f: f[0] == "light",
              "with gravity": lambda f: f[0] == "gravity"}[case]
    found = [letter for letter, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "nastic", "parts": ("shoot", "root", "tendril", "mimosa")}
VARIANTS = [{"case": c, "parts": ("mimosa", "tendril", "shoot", "root")}
            for c in SHOWS if c != "nastic"]
ANSWER = solve(**PARAMS)
