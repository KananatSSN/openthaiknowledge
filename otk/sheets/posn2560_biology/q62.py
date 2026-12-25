"""Q62: in which part of the tubule can sodium reabsorption be adjusted by a hormone when
blood volume changes? The distal tubule (ค), under aldosterone.

Paper problem: aldosterone also acts on the collecting duct (ง). ค is recorded. The
generator's plate leaves the collecting duct without a number, so one answer is right."""

PLACE = {"aldosterone": "distal",
         "filters": "glomerulus",
         "most sodium": "proximal",
         "salty medulla": "loop"}
# part: (percent of filtered sodium taken back, adjusted by aldosterone?, dips into the medulla?)
FACTS = {"glomerulus": (0, False, False), "proximal": (65, False, False), "loop": (25, False, True),
         "distal": (5, True, False)}


def solve(case="aldosterone", parts=("glomerulus", "proximal", "loop", "distal")):
    return parts.index(PLACE[case]) + 1


def check(case="aldosterone", parts=("glomerulus", "proximal", "loop", "distal")):
    wanted = {"aldosterone": lambda f: f[1],
              "filters": lambda f: f[0] == 0,
              "most sodium": lambda f: f[0] > 50,
              "salty medulla": lambda f: f[2]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "aldosterone", "parts": ("glomerulus", "proximal", "loop", "distal")}
VARIANTS = [{"case": c, "parts": ("loop", "glomerulus", "distal", "proximal")}
            for c in PLACE if c != "aldosterone"]
ANSWER = solve(**PARAMS)
