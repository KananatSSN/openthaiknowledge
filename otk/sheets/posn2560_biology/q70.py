"""Q70: which process makes a recombinant DNA molecule? Joining a plasmid to a human hormone
gene (ก). Moving a nucleus or a whole chromosome into another cell joins no DNA.

The generator numbers four steps of cloning a gene and asks for one."""

STEP = {"joined molecule": "join",
        "restriction enzyme": "cut",
        "transformation": "insert",
        "many copies": "copy"}
# step: (DNA pieces before, DNA pieces after, is a cell involved?)
FACTS = {"cut": (2, 4, False), "join": (2, 1, False), "insert": (1, 1, True), "copy": (1, 5, True)}


def solve(case="joined molecule", parts=("cut", "join", "insert", "copy")):
    return parts.index(STEP[case]) + 1


def check(case="joined molecule", parts=("cut", "join", "insert", "copy")):
    wanted = {"joined molecule": lambda f: f[1] < f[0],
              "restriction enzyme": lambda f: f[1] > f[0] and not f[2],
              "transformation": lambda f: f[2] and f[1] == f[0],
              "many copies": lambda f: f[2] and f[1] > f[0]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "joined molecule", "parts": ("cut", "join", "insert", "copy")}
VARIANTS = [{"case": c, "parts": ("insert", "cut", "copy", "join")}
            for c in STEP if c != "joined molecule"]
ANSWER = solve(**PARAMS)
