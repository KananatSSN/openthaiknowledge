"""ข้อ 25 — a = the 0s in the 8-bit codes of "MAHIDOL WITTAYANUSORN SCHOOL" (133) and b = the 1s in "mahidol wittayanusorn school" (117),
spaces included: |a − b| = 16.

The answer is |a − b|. ``solve`` formats in binary; ``check`` tests bits with shifts.
"""

PARAMS = {"upper": "MAHIDOL WITTAYANUSORN SCHOOL", "lower": "mahidol wittayanusorn school"}
ANSWER = 16
VARIANTS = [{"upper": "MWIT", "lower": "mwit"}, {"upper": "A B", "lower": "a b"}, {"upper": "KVIS", "lower": "kvis"}]
NOTE = "Spaces are counted (00100000), as the transcriber did; without them the answer would be 4."


def solve(upper="MAHIDOL WITTAYANUSORN SCHOOL", lower="mahidol wittayanusorn school"):
    a = sum(format(ord(ch), "08b").count("0") for ch in upper)
    b = sum(format(ord(ch), "08b").count("1") for ch in lower)
    return abs(a - b)


def check(upper="MAHIDOL WITTAYANUSORN SCHOOL", lower="mahidol wittayanusorn school"):
    a = sum(1 for ch in upper for i in range(8) if not (ord(ch) >> i) & 1)
    b = sum(1 for ch in lower for i in range(8) if (ord(ch) >> i) & 1)
    return abs(a - b)
