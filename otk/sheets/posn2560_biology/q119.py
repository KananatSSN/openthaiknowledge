"""Q119: which statement about evolution is wrong? That Charles Darwin put forward the law of use
and disuse (ก). That was Lamarck; Darwin explained evolution by natural selection.

The generator matches birds' bills to their food."""

BILL = {"cracks seeds": "cone",
        "picks insects": "needle",
        "reaches nectar": "curved",
        "tears meat": "hooked"}
# bill: (deep at the base?, longer than the head?, tip hooked down?)
FACTS = {"cone": (True, False, False), "needle": (False, False, False), "curved": (False, True, False),
         "hooked": (True, False, True)}


def solve(case="cracks seeds", parts=("cone", "needle", "curved", "hooked")):
    return "ABCD"[parts.index(BILL[case])]


def check(case="cracks seeds", parts=("cone", "needle", "curved", "hooked")):
    wanted = {"cracks seeds": lambda f: f[0] and not f[2],
              "picks insects": lambda f: not any(f),
              "reaches nectar": lambda f: f[1],
              "tears meat": lambda f: f[2]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "cracks seeds", "parts": ("cone", "needle", "curved", "hooked")}
VARIANTS = [{"case": c, "parts": ("curved", "cone", "hooked", "needle")}
            for c in BILL if c != "cracks seeds"]
ANSWER = solve(**PARAMS)
