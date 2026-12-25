"""Q86: which numbered parts can be found in the ovary of a woman five months pregnant? 3 and 4
(ค), the corpus luteum and the scar of an older one. Ovulation has stopped, so 2 is absent.

Paper problem: small follicles stay in the ovary all through pregnancy, so ข (1, 3 and 4) can
be argued if 1 is any follicle. It is drawn as a growing one, so ค is recorded."""

PART = {"kept in pregnancy": "luteum",
        "old scar": "albicans",
        "leaves the ovary": "oocyte",
        "grows with FSH": "follicle"}
# part: (inside the ovary?, made after ovulation?, makes hormones?)
FACTS = {"follicle": (True, False, True), "oocyte": (False, False, False), "luteum": (True, True, True),
         "albicans": (True, True, False)}


def solve(case="kept in pregnancy", parts=("follicle", "oocyte", "luteum", "albicans")):
    return parts.index(PART[case]) + 1


def check(case="kept in pregnancy", parts=("follicle", "oocyte", "luteum", "albicans")):
    wanted = {"kept in pregnancy": lambda f: f[1] and f[2],
              "old scar": lambda f: f[1] and not f[2],
              "leaves the ovary": lambda f: not f[0],
              "grows with FSH": lambda f: f[0] and not f[1]}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "kept in pregnancy", "parts": ("follicle", "oocyte", "luteum", "albicans")}
VARIANTS = [{"case": c, "parts": ("luteum", "follicle", "albicans", "oocyte")}
            for c in PART if c != "kept in pregnancy"]
ANSWER = solve(**PARAMS)
