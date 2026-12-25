"""Q127: which substance is released inside a muscle cell and leads to contraction? Calcium (ค),
from the sarcoplasmic reticulum. It binds troponin on the thin filament."""

PART = {"stores calcium": "reticulum",
        "releases the transmitter": "nerve_ending",
        "carries the impulse in": "t_tubule",
        "calcium binds here": "thin_filament"}
# part: (step in the chain, what it hands on)
FACTS = {"nerve_ending": (1, "acetylcholine"), "t_tubule": (2, "impulse"), "reticulum": (3, "calcium"),
         "thin_filament": (4, None)}


def solve(case="stores calcium", parts=("nerve_ending", "t_tubule", "reticulum", "thin_filament")):
    return parts.index(PART[case]) + 1


def check(case="stores calcium", parts=("nerve_ending", "t_tubule", "reticulum", "thin_filament")):
    wanted = {"stores calcium": lambda f: f[1] == "calcium",
              "releases the transmitter": lambda f: f[1] == "acetylcholine",
              "carries the impulse in": lambda f: f[1] == "impulse",
              "calcium binds here": lambda f: f[0] == 4}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "stores calcium", "parts": ("nerve_ending", "t_tubule", "reticulum", "thin_filament")}
VARIANTS = [{"case": c, "parts": ("reticulum", "nerve_ending", "thin_filament", "t_tubule")}
            for c in PART if c != "stores calcium"]
ANSWER = solve(**PARAMS)
