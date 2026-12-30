"""ข้อ 30 — f(j) is counted j + … + 10 times: 55, 54, 52, 49, 45, 40, 34, 27, 19, 10, and 63 = 34 + 19 + 10 only: 7 + 9 + 10 = 26.

``check`` runs through the partial sums of f; v is the 63."""
PARAMS = {'v': 63}
ANSWER = 26
VARIANTS = [{'v': 29}]


def solve(v=63):
    weights = [sum(range(j, 11)) for j in range(1, 11)]
    found = []

    def fill(k, left, total):
        if left == 0:
            found.append(total)
        elif k < 10:
            for n in range(left // weights[k] + 1):
                fill(k + 1, left - n * weights[k], total + n * (k + 1))
    fill(0, v, 0)
    assert len(set(found)) == 1
    return found[0]


def check(v=63):
    # partial sums S₁ ≤ S₂ ≤ … ≤ S₁₀ with Σ k·S_k = v; Σ j·f(j) = 10·S₁₀ − (S₁ + … + S₉)
    results = set()

    def walk(k, last, left, before):
        if k == 10:
            if left % 10 == 0 and left // 10 >= last:
                results.add(left - before)
            return
        s = last
        while k * s <= left:
            walk(k + 1, s, left - k * s, before + s)
            s += 1
    walk(1, 0, v, 0)
    assert len(results) == 1
    return results.pop()
