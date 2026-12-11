"""ข้อ 28 — 2¹⁰⁰/(2¹⁰⁰ − m) is a positive integer when 2¹⁰⁰ − m = 2ᵏ with 0 ≤ k < 100, so S = {2¹⁰⁰ − 2ᵏ} and its sum is
100 · 2¹⁰⁰ − (2¹⁰⁰ − 1) = 99 · 2¹⁰⁰ + 1.

The answer is the sum for N = 2ᵉ. ``solve`` uses the closed form; ``check`` adds the members."""

PARAMS = {'e': 100}
ANSWER = 99 * 2 ** 100 + 1
VARIANTS = [{'e': 1}, {'e': 10}, {'e': 37}]


def solve(e=100):
    return (e - 1) * 2 ** e + 1


def check(e=100):
    N = 2 ** e
    return sum(N - 2 ** k for k in range(e))
