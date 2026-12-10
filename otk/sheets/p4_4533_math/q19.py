"""ข้อ 19 — a square of side 45 m has area 2,025 m² (option 1).

The answer is side². ``check`` counts unit squares."""

PARAMS = {'s': 45}
ANSWER = 2025
VARIANTS = [{'s': 50}, {'s': 32}, {'s': 17}]


def solve(s=45):
    return s * s


def check(s=45):
    return sum(1 for _ in range(s) for _ in range(s))
