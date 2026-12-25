"""Q54: which kind of sexual reproduction is common in protozoa? Conjugation (ค).
Budding, binary fission and spore formation are asexual.

The generator shows four ways of reproducing and asks for one from a description."""

WAY = {"exchanges genes": "conjugation", "two equal halves": "fission", "small outgrowth": "budding",
       "many at once": "schizogony"}
# way: (parents, daughters from one division, daughters equal?, genes exchanged?)
FACTS = {"conjugation": (2, 0, True, True), "fission": (1, 2, True, False),
         "budding": (1, 2, False, False), "schizogony": (1, 16, True, False)}


def solve(case="exchanges genes", parts=("conjugation", "fission", "budding", "schizogony")):
    return "ABCD"[parts.index(WAY[case])]


def check(case="exchanges genes", parts=("conjugation", "fission", "budding", "schizogony")):
    wanted = {"exchanges genes": lambda f: f[3], "two equal halves": lambda f: f[1] == 2 and f[2],
              "small outgrowth": lambda f: not f[2], "many at once": lambda f: f[1] > 2}[case]
    found = [letter for letter, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "exchanges genes", "parts": ("conjugation", "fission", "budding", "schizogony")}
VARIANTS = [{"case": c, "parts": ("budding", "schizogony", "conjugation", "fission")}
            for c in WAY if c != "exchanges genes"]
ANSWER = solve(**PARAMS)
