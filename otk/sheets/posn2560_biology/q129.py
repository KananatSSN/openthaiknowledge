"""Q129: which animal can move both forwards and backwards fast? The squid (ง), which turns its
funnel to aim the jet of water."""

ANIMAL = {"fast both ways": "squid",
          "ring and long muscles": "earthworm",
          "pulsing bell": "jellyfish",
          "side muscles in turn": "shark"}
# animal: (jet of water?, fast?, muscles that pull against each other)
FACTS = {"squid": (True, True, None), "earthworm": (False, False, "ring and long"),
         "jellyfish": (True, False, None), "shark": (False, True, "left and right")}


def solve(case="fast both ways", parts=("squid", "earthworm", "jellyfish", "shark")):
    return "ABCD"[parts.index(ANIMAL[case])]


def check(case="fast both ways", parts=("squid", "earthworm", "jellyfish", "shark")):
    wanted = {"fast both ways": lambda f: f[0] and f[1],
              "ring and long muscles": lambda f: f[2] == "ring and long",
              "pulsing bell": lambda f: f[0] and not f[1],
              "side muscles in turn": lambda f: f[2] == "left and right"}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "fast both ways", "parts": ("squid", "earthworm", "jellyfish", "shark")}
VARIANTS = [{"case": c, "parts": ("jellyfish", "squid", "shark", "earthworm")}
            for c in ANIMAL if c != "fast both ways"]
ANSWER = solve(**PARAMS)
