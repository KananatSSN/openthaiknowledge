"""ข้อ 12 — Four neighbouring numbers have the sum 4n + 6, not 2564; 639 + 640 + 642 + 643 = 2564 has C − I = 4.

``check`` searches all numbers; s is the 2564."""
PARAMS = {'s': 2564}
ANSWER = 4
VARIANTS = [{'s': 2566}]


def solve(s=2564):
    return 3 if s % 4 == 2 else 4                           # 4n + 7, 4n + 8 and 4n + 9 cover the other remainders


def check(s=2564):
    return min(c - i for i in range(s // 4 - 20, s // 4 + 1) for t in range(i + 1, i + 20) for m in range(t + 1, i + 25)
               for c in (s - i - t - m,) if c > m)

