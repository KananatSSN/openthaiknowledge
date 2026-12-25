"""Q72: which cell's wall does not take up safranin? Collenchyma (ง). Safranin stains lignin,
which vessels, fibres and tracheids have."""

CELL = {"thick, no lignin": "collenchyma",
        "almost no hollow": "fiber",
        "carries water": "vessel",
        "thin, living": "parenchyma"}
# cell: (lignin in the wall?, wall as a share of the cell's radius, alive when mature?)
FACTS = {"collenchyma": (False, 0.3, True), "fiber": (True, 0.75, False), "vessel": (True, 0.2, False),
         "parenchyma": (False, 0.05, True)}


def solve(case="thick, no lignin", parts=("collenchyma", "fiber", "vessel", "parenchyma")):
    return "ABCD"[parts.index(CELL[case])]


def check(case="thick, no lignin", parts=("collenchyma", "fiber", "vessel", "parenchyma")):
    wanted = {"thick, no lignin": lambda f: not f[0] and f[1] > 0.1,
              "almost no hollow": lambda f: f[1] > 0.5,
              "carries water": lambda f: f[0] and f[1] < 0.5,
              "thin, living": lambda f: f[2] and f[1] < 0.1}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "thick, no lignin", "parts": ("collenchyma", "fiber", "vessel", "parenchyma")}
VARIANTS = [{"case": c, "parts": ("vessel", "collenchyma", "parenchyma", "fiber")}
            for c in CELL if c != "thick, no lignin"]
ANSWER = solve(**PARAMS)
