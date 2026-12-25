"""Q97: which is a property of a population? Its age structure (ข). One individual can grow, be
born or die, and a food chain belongs to a community.

Paper problem: ก, birth and death, would also be right if it said birth and death rates. The
generator compares four age structures."""

from otk.sets._support.ecology_diagrams import AGE_GROUPS

SHAPE = {"grows fast": "growing",
         "holds steady": "steady",
         "will shrink": "shrinking",
         "many incoming workers": "workers"}
# shape: (share under 20 over share aged 40 to 59, males for each female aged 20 to 39)
FACTS = {}
for _name, _groups in AGE_GROUPS.items():
    _both = [males + females for males, females in _groups]
    FACTS[_name] = (sum(_both[:2]) / sum(_both[4:6]),
                    sum(m for m, _ in _groups[2:4]) / sum(w for _, w in _groups[2:4]))


def solve(case="grows fast", parts=("growing", "steady", "shrinking", "workers")):
    return "ABCD"[parts.index(SHAPE[case])]


def check(case="grows fast", parts=("growing", "steady", "shrinking", "workers")):
    wanted = {"grows fast": lambda f: f[0] > 2,
              "holds steady": lambda f: 0.9 < f[0] < 1.5 and f[1] < 1.2,
              "will shrink": lambda f: f[0] < 0.6,
              "many incoming workers": lambda f: f[1] > 2}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "grows fast", "parts": ("growing", "steady", "shrinking", "workers")}
VARIANTS = [{"case": c, "parts": ("shrinking", "growing", "workers", "steady")}
            for c in SHAPE if c != "grows fast"]
ANSWER = solve(**PARAMS)
