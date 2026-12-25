"""Q15: a bag that lets only monosaccharides (and water) through holds sucrose
and sits in a sucrose solution; its mass rises. So the outside is hypotonic and
water enters, raising the turgor pressure; sucrose cannot cross. Statements 1
and 2 are right, the paper's option ก.

The generator gives the bag's concentration and asks which outside solution
fits the graph. The answer is (outside concentration, what moved)."""


def solve(trend="gain", inside=0.4, options=(0.2, 0.6)):
    wanted = [c for c in options if (c < inside) == (trend == "gain") and c != inside]
    return (wanted[0], "water") if len(wanted) == 1 else None


def check(trend="gain", inside=0.4, options=(0.2, 0.6)):
    """Let water cross step by step, sucrose held on its own side, and watch the mass."""
    fits = []
    for outside in options:
        volume, solute = 1.0, inside
        for _ in range(200):
            volume += 0.05 * (solute / volume - outside)
        if (volume > 1.001 and trend == "gain") or (volume < 0.999 and trend == "loss"):
            fits.append(outside)
    return (fits[0], "water") if len(fits) == 1 else None


PARAMS = {"trend": "gain", "inside": 0.4, "options": (0.2, 0.6)}
VARIANTS = [{"trend": "loss", "inside": 0.4, "options": (0.2, 0.6)},
            {"trend": "gain", "inside": 0.7, "options": (0.9, 0.5)},
            {"trend": "loss", "inside": 0.3, "options": (0.1, 0.5)}]
ANSWER = solve(**PARAMS)
