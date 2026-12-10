"""ข้อ 14 — the letters alternate from the front of the alphabet (A, B, C, D) and the back (Z, Y, X, …), so next is W (option 4).

The answer is the k-th term of the pattern (1-based). ``check`` builds the pattern by taking letters alternately from the two ends."""

PARAMS = {'k': 8}
ANSWER = "W"
VARIANTS = [{'k': 9}, {'k': 10}, {'k': 3}]


def solve(k=8):
    import string
    a = string.ascii_uppercase
    i = (k - 1) // 2
    return a[i] if k % 2 else a[25 - i]


def check(k=8):
    import string
    front, back = list(string.ascii_uppercase), list(string.ascii_uppercase[::-1])
    out = []
    while len(out) < k:
        out.append(front.pop(0))
        out.append(back.pop(0))
    return out[k - 1]
