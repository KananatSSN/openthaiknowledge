"""Q14: the release of pectin as a plant cell plate forms is like which process in
animal cells? Exocytosis (ค): Golgi vesicles fuse with a membrane and empty.

The generator gives an event and asks for the panel that shows its process."""

SHOWS = {"pectin": "exocytosis", "insulin": "exocytosis", "neurotransmitter": "exocytosis",
         "droplets": "pinocytosis", "bacterium": "phagocytosis", "amoeba": "phagocytosis",
         "sodium": "pump"}
# (moves outward, moves in a vesicle, moves a whole solid particle)
EVENT = {"pectin": (True, True, False), "insulin": (True, True, False),
         "neurotransmitter": (True, True, False), "droplets": (False, True, False),
         "bacterium": (False, True, True), "amoeba": (False, True, True),
         "sodium": (True, False, False)}
PROCESS = {(True, True, False): "exocytosis", (False, True, False): "pinocytosis",
           (False, True, True): "phagocytosis", (True, False, False): "pump"}


def solve(event="pectin", parts=("pinocytosis", "pump", "exocytosis", "phagocytosis")):
    return "ABCD"[parts.index(SHOWS[event])]


def check(event="pectin", parts=("pinocytosis", "pump", "exocytosis", "phagocytosis")):
    return next(x for x, part in zip("ABCD", parts) if part == PROCESS[EVENT[event]])


PARAMS = {"event": "pectin", "parts": ("pinocytosis", "pump", "exocytosis", "phagocytosis")}
VARIANTS = [{"event": e, "parts": ("exocytosis", "phagocytosis", "pump", "pinocytosis")}
            for e in SHOWS if e != "pectin"]
ANSWER = solve(**PARAMS)
