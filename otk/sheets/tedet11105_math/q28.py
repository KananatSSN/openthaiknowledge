"""ข้อ 28 — 78 and 91.

``check`` tries the numbers; the ratio is a to a + 1 and the sum lies between s and t."""
PARAMS = {'a': 6, 's': 160, 't': 180}
ANSWER = 25
VARIANTS = [{'a': 4, 's': 70, 't': 90}]


def solve(a=6, s=160, t=180):
    low = next(n for n in range(1, 99) for m in range(n, 99) if n * (n + 1) * (a + 1) == m * (m + 1) * a and s < (n * (n + 1) + m * (m + 1)) // 2 < t)
    high = next(m for m in range(low, 99) if low * (low + 1) * (a + 1) == m * (m + 1) * a)
    return low + high


def check(a=6, s=160, t=180):
    sums, total = {}, 0
    for n in range(1, 99):
        total += n
        sums[total] = n
    found = []
    for total in range(s + 1, t):
        # the sum has 2a + 1 equal parts
        if total % (2 * a + 1) == 0:
            part = total // (2 * a + 1)
            if a * part in sums and (a + 1) * part in sums:
                found.append(sums[a * part] + sums[(a + 1) * part])
    return found[0] if len(found) == 1 else None

