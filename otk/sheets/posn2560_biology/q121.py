"""Q121: how do a neurotransmitter (T) and a neurohormone (H) travel? T does not use the blood,
H does (ง). T crosses the narrow gap of a synapse; H is released by a nerve cell into a vessel."""

ROUTE = {"neurotransmitter": "synapse",
         "neurohormone": "neurohormone",
         "endocrine hormone": "gland_hormone",
         "local signal": "local_signal"}
# route: (sent by a nerve cell?, carried by the blood?)
FACTS = {"synapse": (True, False), "neurohormone": (True, True), "gland_hormone": (False, True),
         "local_signal": (False, False)}


def solve(case="neurotransmitter", parts=("synapse", "neurohormone", "gland_hormone", "local_signal")):
    return "ABCD"[parts.index(ROUTE[case])]


def check(case="neurotransmitter", parts=("synapse", "neurohormone", "gland_hormone", "local_signal")):
    wanted = {"neurotransmitter": lambda f: f == (True, False),
              "neurohormone": lambda f: f == (True, True),
              "endocrine hormone": lambda f: f == (False, True),
              "local signal": lambda f: f == (False, False)}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "neurotransmitter", "parts": ("synapse", "neurohormone", "gland_hormone", "local_signal")}
VARIANTS = [{"case": c, "parts": ("gland_hormone", "synapse", "local_signal", "neurohormone")}
            for c in ROUTE if c != "neurotransmitter"]
ANSWER = solve(**PARAMS)
