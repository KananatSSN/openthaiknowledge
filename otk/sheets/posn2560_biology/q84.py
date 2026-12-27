"""Q84: onion skin looks the same in 0.1% glucose as in distilled water. What is the solution?
Hypotonic to the cells (ข): water enters and the walls stop them swelling further.

0.1% glucose is 1 g per litre, about 0.006 mol per litre, far below a plant cell's sap."""

from otk.sets._support.transport_diagrams import CELL_SAP, ONION_BATHS, protoplast_share

BATH = {"0.1% glucose": "dilute",
        "equal to the sap": "matching",
        "0.5 M": "strong",
        "1.0 M": "very_strong"}
# bath: (osmoles per litre against the sap's, share of its volume the protoplast keeps)
FACTS = {bath: (outside / CELL_SAP, protoplast_share(bath)) for bath, outside in ONION_BATHS.items()}


def solve(case="0.1% glucose", parts=("dilute", "matching", "strong", "very_strong")):
    return "ABCD"[parts.index(BATH[case])]


def check(case="0.1% glucose", parts=("dilute", "matching", "strong", "very_strong")):
    wanted = {"0.1% glucose": lambda f: f[0] < 1,
              "equal to the sap": lambda f: f[0] == 1,
              "0.5 M": lambda f: 0.5 < f[1] < 1,
              "1.0 M": lambda f: f[1] < 0.5}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "0.1% glucose", "parts": ("dilute", "matching", "strong", "very_strong")}
VARIANTS = [{"case": c, "parts": ("strong", "dilute", "very_strong", "matching")}
            for c in BATH if c != "0.1% glucose"]
ANSWER = solve(**PARAMS)
