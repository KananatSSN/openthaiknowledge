"""Q6: a stronger objective shows a larger but dimmer picture, so the diaphragm must be opened to keep
the brightness (ข). ก has the brightness backwards, and ง the fine focus: a strong lens needs less turning."""

VIEW = {"larger_dimmer": (2.5, 0.5), "larger_even": (2.5, 1.0), "same_dimmer": (1.0, 0.5),
        "smaller_brighter": (0.4, 1.25)}  # (size, brightness) beside the 10x view
STEPS = {"stronger then opened": ("stronger", "open"), "stronger": ("stronger",), "closed": ("close",),
         "weaker": ("weaker",)}


def solve(case="stronger then opened", parts=("larger_dimmer", "larger_even", "same_dimmer", "smaller_brighter")):
    picture = {"stronger then opened": "larger_even", "stronger": "larger_dimmer", "closed": "same_dimmer",
               "weaker": "smaller_brighter"}
    return "ABCD"[parts.index(picture[case])]


def check(case="stronger then opened", parts=("larger_dimmer", "larger_even", "same_dimmer", "smaller_brighter")):
    """Follow size and light step by step, then find the view that changed the same way."""
    size, light = 0, 0
    for step in STEPS[case]:
        size += {"stronger": 1, "weaker": -1}.get(step, 0)
        light += {"stronger": -1, "weaker": 1, "open": 1, "close": -1}[step]

    def way(value):
        return (value > 1) - (value < 1)
    found = [m for m, p in zip("ABCD", parts) if (way(VIEW[p][0]), way(VIEW[p][1])) == (size, light)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "stronger then opened", "parts": ("larger_dimmer", "larger_even", "same_dimmer", "smaller_brighter")}
VARIANTS = [{"case": c, "parts": ("same_dimmer", "larger_dimmer", "smaller_brighter", "larger_even")}
            for c in ("stronger", "closed", "weaker")]
ANSWER = solve(**PARAMS)
