"""Q30: a swallowed headache drug reaches the brain by the shortest way through
liver, heart, lungs, heart: option ข.

The generator changes how the drug enters and where it acts."""

from itertools import product

# Where blood goes next. The heart's two sides are separate pumps.
FLOW = {"intestine": ("liver",), "liver": ("right heart",), "arm": ("right heart",),
        "brain": ("right heart",), "kidneys": ("right heart",), "right heart": ("lungs",),
        "lungs": ("left heart",),
        "left heart": ("brain", "kidneys", "liver", "intestine", "arm")}


def _organ(stop):
    return "heart" if stop.endswith("heart") else stop


def solve(source="intestine", target="brain"):
    """Breadth-first search; returns the organs between the two ends."""
    queue = [(source,)]
    while queue:
        path = queue.pop(0)
        if path[-1] == target and len(path) > 1:
            return tuple(_organ(stop) for stop in path[1:-1])
        queue += [(*path, stop) for stop in FLOW[path[-1]] if stop not in path[1:]]
    return None


def check(source="intestine", target="brain"):
    """Try every string of stops, shortest first."""
    for length in range(1, 6):
        for stops in product(FLOW, repeat=length):
            path = (source, *stops, target)
            if all(b in FLOW[a] for a, b in zip(path, path[1:])):
                return tuple(_organ(stop) for stop in stops)
    return None


PARAMS = {"source": "intestine", "target": "brain"}
VARIANTS = [{"source": "arm", "target": "brain"}, {"source": "intestine", "target": "lungs"},
            {"source": "lungs", "target": "kidneys"}, {"source": "arm", "target": "lungs"}]
ANSWER = solve(**PARAMS)
