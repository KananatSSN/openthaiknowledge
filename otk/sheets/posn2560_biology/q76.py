"""Q76: what do the light reactions make? ATP, NADPH and oxygen (ง). Water is used up, and
sugar comes from the Calvin cycle."""

FLOW = {"powers fixation": "carriers",
        "leaves as gas": "oxygen",
        "gives electrons": "water",
        "made from CO2": "sugar"}
# flow: (from, to)
FACTS = {"water": ("outside", "thylakoid"), "oxygen": ("thylakoid", "outside"), "carriers": ("thylakoid", "stroma"),
         "sugar": ("stroma", "outside")}


def solve(case="powers fixation", parts=("water", "oxygen", "carriers", "sugar")):
    return parts.index(FLOW[case]) + 1


def check(case="powers fixation", parts=("water", "oxygen", "carriers", "sugar")):
    wanted = {"powers fixation": lambda f: f == ("thylakoid", "stroma"),
              "leaves as gas": lambda f: f == ("thylakoid", "outside"),
              "gives electrons": lambda f: f[1] == "thylakoid",
              "made from CO2": lambda f: f[0] == "stroma"}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "powers fixation", "parts": ("water", "oxygen", "carriers", "sugar")}
VARIANTS = [{"case": c, "parts": ("carriers", "water", "sugar", "oxygen")}
            for c in FLOW if c != "powers fixation"]
ANSWER = solve(**PARAMS)
