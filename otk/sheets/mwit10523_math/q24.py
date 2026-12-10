"""ข้อ 24 — in 7-bit ASCII (the table is missing), the 0s of "MAHIDOL WITTAYANUSORN SCHOOL" (a = 105) and the 1s of "mahidol wittayanusorn
school" (b = 117), spaces counted: |a − b| = 12.

The answer is |a − b|. ``solve`` formats in binary; ``check`` tests bits with shifts.
"""

PARAMS = {"upper": "MAHIDOL WITTAYANUSORN SCHOOL", "lower": "mahidol wittayanusorn school", "bits": 7}
ANSWER = 12
VARIANTS = [{"bits": 8}, {"upper": "MWIT", "lower": "mwit"}, {"upper": "A B", "lower": "a b"}]
NOTE = "Standard 7-bit ASCII with spaces counted, as the transcriber did (8 bits give 16, as in the 8354 copy)."


def solve(upper="MAHIDOL WITTAYANUSORN SCHOOL", lower="mahidol wittayanusorn school", bits=7):
    a = sum(format(ord(ch), f"0{bits}b").count("0") for ch in upper)
    b = sum(format(ord(ch), f"0{bits}b").count("1") for ch in lower)
    return abs(a - b)


def check(upper="MAHIDOL WITTAYANUSORN SCHOOL", lower="mahidol wittayanusorn school", bits=7):
    a = sum(1 for ch in upper for i in range(bits) if not (ord(ch) >> i) & 1)
    b = sum(1 for ch in lower for i in range(bits) if (ord(ch) >> i) & 1)
    return abs(a - b)
