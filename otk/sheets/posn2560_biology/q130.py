"""Q130: which statement about pheromones is wrong? That they have no effect on animal behaviour
(ก). They act on others of the same species, not on the maker, by touch, food or smell."""

SCENE = {"not a pheromone": "flower_scent",
         "trail": "ant_trail",
         "mate": "moth_scent",
         "taken in as food": "queen_bee"}
# scene: (do maker and receiver belong to one species?, what it is for)
FACTS = {"ant_trail": (True, "trail"), "moth_scent": (True, "mating"), "queen_bee": (True, "holding the colony together"),
         "flower_scent": (False, "pollination")}


def solve(case="not a pheromone", parts=("ant_trail", "moth_scent", "queen_bee", "flower_scent")):
    return "ABCD"[parts.index(SCENE[case])]


def check(case="not a pheromone", parts=("ant_trail", "moth_scent", "queen_bee", "flower_scent")):
    wanted = {"not a pheromone": lambda f: not f[0],
              "trail": lambda f: f[1] == "trail",
              "mate": lambda f: f[1] == "mating",
              "taken in as food": lambda f: "colony" in f[1]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "not a pheromone", "parts": ("ant_trail", "moth_scent", "queen_bee", "flower_scent")}
VARIANTS = [{"case": c, "parts": ("queen_bee", "ant_trail", "flower_scent", "moth_scent")}
            for c in SCENE if c != "not a pheromone"]
ANSWER = solve(**PARAMS)
