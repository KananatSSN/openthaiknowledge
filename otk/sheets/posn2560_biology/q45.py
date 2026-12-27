"""Q45: which part of the brain helps to control the body's movement? The cerebellum (ก).

Paper problem: the cerebrum also starts voluntary movement; "helps" points to the
cerebellum. The generator names the job in full."""

DOES = {"coordinates movement": "cerebellum", "starts voluntary movement": "cerebrum",
        "breathing and heartbeat": "medulla", "temperature and hunger": "hypothalamus"}
# What is lost when a part is damaged, for the check.
DAMAGE = {"cerebellum": "staggers and overshoots", "cerebrum": "paralysed on one side",
          "medulla": "stops breathing", "hypothalamus": "cannot hold a steady temperature"}
SIGN = {"coordinates movement": "staggers", "starts voluntary movement": "paralysed",
        "breathing and heartbeat": "breathing", "temperature and hunger": "temperature"}


def solve(job="coordinates movement", parts=("cerebrum", "hypothalamus", "medulla", "cerebellum")):
    return parts.index(DOES[job]) + 1


def check(job="coordinates movement", parts=("cerebrum", "hypothalamus", "medulla", "cerebellum")):
    found = [i + 1 for i, part in enumerate(parts) if SIGN[job] in DAMAGE[part]]
    return found[0] if len(found) == 1 else None


PARAMS = {"job": "coordinates movement",
          "parts": ("cerebrum", "hypothalamus", "medulla", "cerebellum")}
VARIANTS = [{"job": j, "parts": ("medulla", "cerebellum", "cerebrum", "hypothalamus")}
            for j in DOES if j != "coordinates movement"]
ANSWER = solve(**PARAMS)
