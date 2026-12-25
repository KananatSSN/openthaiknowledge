"""ข้อ 41 — Q₃ is at 112.5 of 150: 149.5 + 10·42.5/50 = 158, more than 150: choice 3. The median is 150.5, the mode in 150–159, P₂₀ = 139.5.

``counts`` are the numbers of students. The answer lists the right choices. ``check`` finds the positions by bisection."""
PARAMS = {'counts': (10, 20, 40, 50, 30)}
ANSWER = (3,)
VARIANTS = [{'counts': (10, 50, 40, 20, 30)}, {'counts': (5, 5, 20, 60, 60)}, {'counts': (10, 10, 20, 50, 60)}]


def solve(counts):
    def place(part):
        want, below = part * sum(counts), 0
        for i, c in enumerate(counts):
            if below + c >= want:
                return 119.5 + 10 * i + 10 * (want - below) / c
            below += c
    j = counts.index(max(counts))
    side = lambda i: counts[j] - (counts[i] if 0 <= i < len(counts) else 0)
    mode = 119.5 + 10 * j + 10 * side(j - 1) / (side(j - 1) + side(j + 1))
    right = (place(0.5) < 149, mode < 147, place(0.75) > 150, place(0.2) > 145)
    return tuple(i for i, r in enumerate(right, 1) if r)


def check(counts):
    under = lambda h: sum(c * min(1, max(0, (h - 119.5 - 10 * i) / 10)) for i, c in enumerate(counts)) / sum(counts)
    middle = 124.5 + 10 * max(range(5), key=lambda i: counts[i])
    right = (under(149) > 0.5, middle < 147, under(150) < 0.75, under(145) < 0.2)
    return tuple(i for i, r in enumerate(right, 1) if r)
