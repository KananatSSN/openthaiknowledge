"""Q99: which step of the water cycle is carried out by living things? Transpiration (ง)."""

STEP = {"by living things": "transpiration",
        "from open water": "evaporation",
        "vapour to drops": "condensation",
        "falls": "precipitation"}
# step: (from, to, form at the end)
FACTS = {"evaporation": ("sea", "air", "gas"), "transpiration": ("plant", "air", "gas"),
         "condensation": ("air", "cloud", "liquid"), "precipitation": ("cloud", "ground", "liquid")}


def solve(case="by living things", parts=("evaporation", "transpiration", "condensation", "precipitation")):
    return parts.index(STEP[case]) + 1


def check(case="by living things", parts=("evaporation", "transpiration", "condensation", "precipitation")):
    wanted = {"by living things": lambda f: f[0] == "plant",
              "from open water": lambda f: f[0] == "sea",
              "vapour to drops": lambda f: f[1] == "cloud",
              "falls": lambda f: f[1] == "ground"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "by living things", "parts": ("evaporation", "transpiration", "condensation", "precipitation")}
VARIANTS = [{"case": c, "parts": ("condensation", "evaporation", "precipitation", "transpiration")}
            for c in STEP if c != "by living things"]
ANSWER = solve(**PARAMS)
