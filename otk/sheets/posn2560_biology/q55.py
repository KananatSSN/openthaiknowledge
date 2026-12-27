"""Q55: which statement about fungi is right? Chytrids make swimming reproductive cells
(ก). Baker's yeast has no fruiting body, basidiospores stand outside the basidium, and a
zygospore is a product of sexual reproduction.

The generator shows four fungi's reproductive structures and asks for one."""

FUNGUS = {"swims": "chytrid", "inside a sac": "ascomycete", "outside a club": "basidiomycete",
          "two hyphae fuse": "zygomycete"}
# fungus: (has flagella?, spores lie, spores in each unit)
FACTS = {"chytrid": (True, "inside", None), "zygomycete": (False, "thick wall", 1),
         "ascomycete": (False, "inside", 8), "basidiomycete": (False, "outside", 4)}


def solve(case="swims", parts=("chytrid", "zygomycete", "ascomycete", "basidiomycete")):
    return "ABCD"[parts.index(FUNGUS[case])]


def check(case="swims", parts=("chytrid", "zygomycete", "ascomycete", "basidiomycete")):
    wanted = {"swims": lambda f: f[0], "inside a sac": lambda f: f[1] == "inside" and not f[0],
              "outside a club": lambda f: f[1] == "outside", "two hyphae fuse": lambda f: f[2] == 1}[case]
    found = [letter for letter, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "swims", "parts": ("chytrid", "zygomycete", "ascomycete", "basidiomycete")}
VARIANTS = [{"case": c, "parts": ("basidiomycete", "chytrid", "zygomycete", "ascomycete")}
            for c in FUNGUS if c != "swims"]
ANSWER = solve(**PARAMS)
