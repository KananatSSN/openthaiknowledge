"""Q47: why does a child stagger after spinning round? The fluid in the semicircular
canals is still moving (ง).

The generator marks four moments on a graph of the head's speed."""

MOMENT = {"fluid still moving": "stopped", "fluid lags": "starting", "moving together": "steady",
          "both at rest": "still"}
TIMES = {"still": 0.8, "starting": 2.0, "steady": 60.0, "stopped": 61.5}


def _head(t):
    """The head's speed: at rest, speeding up, steady, then stopped within a second."""
    if t < 1.5:
        return 0.0
    return min((t - 1.5) / 0.9, 1.0) if t < 60.2 else max(1 - (t - 60.2) / 0.8, 0.0)


def solve(case="fluid still moving", parts=("still", "starting", "steady", "stopped")):
    return "ABCD"[parts.index(MOMENT[case])]


def check(case="fluid still moving", parts=("still", "starting", "steady", "stopped")):
    """Let friction with the wall drag the fluid along, and read both speeds."""
    seen, fluid, t, step = {}, 0.0, 0.0, 0.01
    while t < 62:
        for name, when in TIMES.items():
            if abs(t - when) < step / 2:
                seen[name] = (_head(t), fluid)
        fluid += step * (_head(t) - fluid) / 6
        t += step
    wanted = {"fluid still moving": lambda h, f: h < 0.01 and f > 0.3,
              "fluid lags": lambda h, f: h - f > 0.3,
              "moving together": lambda h, f: h > 0.5 and abs(h - f) < 0.05,
              "both at rest": lambda h, f: h + f < 0.01}[case]
    found = [letter for letter, part in zip("ABCD", parts) if wanted(*seen[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "fluid still moving", "parts": ("still", "starting", "steady", "stopped")}
VARIANTS = [{"case": c, "parts": ("steady", "stopped", "still", "starting")}
            for c in MOMENT if c != "fluid still moving"]
ANSWER = solve(**PARAMS)
