"""Q22: which event is digestion inside a cell? A neutrophil destroying germs (ข).
Fat is digested in the gut's cavity, a cytotoxic T cell makes its target burst
from outside, and enzymes fixed in the gut membrane act on its outer face."""

INSIDE = {"neutrophil": True, "amoeba": True, "paramecium": True, "sponge": True,
          "autophagy": True, "fat": False, "t_cell": False, "brush_border": False,
          "pepsin": False, "bread_mould": False, "spider": False}
# Where the enzyme meets its food, recorded separately for the check.
PLACE = {"neutrophil": "phagolysosome", "amoeba": "food vacuole", "paramecium": "food vacuole",
         "sponge": "food vacuole", "autophagy": "lysosome", "fat": "gut cavity",
         "t_cell": "gap between cells", "brush_border": "outer face of membrane",
         "pepsin": "stomach cavity", "bread_mould": "bread", "spider": "prey"}


def solve(events=("fat", "neutrophil", "t_cell", "brush_border"), inside=True):
    found = [i + 1 for i, event in enumerate(events) if INSIDE[event] == inside]
    return found[0] if len(found) == 1 else None


def check(events=("fat", "neutrophil", "t_cell", "brush_border"), inside=True):
    compartments = ("vacuole", "lysosome")
    found = {event for event in events
             if any(word in PLACE[event] for word in compartments) == inside}
    return events.index(found.pop()) + 1 if len(found) == 1 else None


PARAMS = {"events": ("fat", "neutrophil", "t_cell", "brush_border"), "inside": True}
VARIANTS = [{"events": ("amoeba", "pepsin", "spider", "fat"), "inside": True},
            {"events": ("sponge", "bread_mould", "autophagy", "paramecium"), "inside": False},
            {"events": ("neutrophil", "amoeba", "sponge", "t_cell"), "inside": False}]
ANSWER = solve(**PARAMS)
