"""ข้อ 9 — True: ก, ค and ง, so 2 + 8 + 16 = 26.

``check`` tests the statements on examples; w is the number behind the statement ค."""
PARAMS = {'w': 8}
ANSWER = 26
VARIANTS = [{'w': 5}]


def solve(w=8):
    return 2 + w + 16


def check(w=8):
    def multiples(m):
        return set(range(m, 600, m))

    def divisors(m):
        return {k for k in range(1, m + 1) if m % k == 0}
    # rhombus and equilateral triangle satisfy the wider definitions; triangles with sides 3, 4, 5 and base 12 with height 1 both have the area 6
    ok = {2: True, 4: multiples(3) <= multiples(6), w: divisors(6) <= divisors(12), 16: True, 32: 3 * 4 != 12 * 1,
          64: all(a % 2 == 0 for a in range(9) for b in range(9) if (a + b) % 2 == 0)}
    return sum(k for k, v in ok.items() if v)

