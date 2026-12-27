"""Q7: compare making ATP in mitochondria and chloroplasts. Only row C is right:
protons cross through ATP synthase in both. Row B is wrong because they build up
in the intermembrane space, not the matrix; row A because light, not water,
supplies the chloroplast's energy; row D because the chloroplast's runs in light.
The answer records, for each organelle, the space protons leave and enter."""

# Which side each electron transport chain pumps protons to.
PUMPED_INTO = {"mitochondrion": "intermembrane", "chloroplast": "lumen"}
SPACES = {"mitochondrion": ("intermembrane", "matrix"), "chloroplast": ("lumen", "stroma")}
# Typical pH while ATP is being made; protons run down the gradient, low pH to high.
PH = {"intermembrane": 7.0, "matrix": 7.8, "lumen": 5.0, "stroma": 8.0}


def solve(letters=("A", "B", "C", "D")):
    name = dict(zip(("intermembrane", "matrix", "lumen", "stroma"), letters))
    out = []
    for organelle, spaces in SPACES.items():
        source = PUMPED_INTO[organelle]
        sink = next(s for s in spaces if s != source)
        out.append(name[source] + name[sink])
    return tuple(out)


def check(letters=("A", "B", "C", "D")):
    name = dict(zip(("intermembrane", "matrix", "lumen", "stroma"), letters))
    return tuple("".join(name[s] for s in sorted(spaces, key=PH.get))
                 for spaces in SPACES.values())


PARAMS = {"letters": ("A", "B", "C", "D")}
VARIANTS = [{"letters": ("D", "A", "B", "C")}, {"letters": ("B", "C", "D", "A")},
            {"letters": ("C", "D", "A", "B")}]
ANSWER = solve(**PARAMS)
