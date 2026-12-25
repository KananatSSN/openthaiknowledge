"""Q104: which organ acts first when cold weather makes a person shiver? The skin (ค), whose
receptors sense the cold. Sensory nerves then carry the signal to the brain."""

PART = {"first": "skin",
        "carries the signal in": "sensory_nerve",
        "sets the response": "hypothalamus",
        "makes the heat": "muscle"}
# part: place in the chain, from the cold air to the heat made
FACTS = {"skin": 1, "sensory_nerve": 2, "hypothalamus": 3, "muscle": 4}


def solve(case="first", parts=("skin", "sensory_nerve", "hypothalamus", "muscle")):
    return parts.index(PART[case]) + 1


def check(case="first", parts=("skin", "sensory_nerve", "hypothalamus", "muscle")):
    wanted = {"first": lambda f: f == min(FACTS.values()),
              "carries the signal in": lambda f: f == 2,
              "sets the response": lambda f: f == 3,
              "makes the heat": lambda f: f == max(FACTS.values())}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "first", "parts": ("skin", "sensory_nerve", "hypothalamus", "muscle")}
VARIANTS = [{"case": c, "parts": ("hypothalamus", "skin", "muscle", "sensory_nerve")}
            for c in PART if c != "first"]
ANSWER = solve(**PARAMS)
