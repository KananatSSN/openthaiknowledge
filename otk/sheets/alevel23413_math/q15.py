"""ข้อ 15 — 15 is the least value and 25 the first quartile, so about 25% take 15 to 25 minutes; the others are wrong.

``box`` is (least, Q₁, median, Q₃, greatest). The answer lists the correct options.
``check`` gives each quarter of the plot 25%."""

PARAMS = {'box': (15, 25, 35, 50, 70)}
ANSWER = '3'
VARIANTS = [{'box': (15, 25, 30, 40, 50)}, {'box': (15, 20, 25, 50, 70)}, {'box': (25, 30, 50, 60, 70)}]


def solve(box=(15, 25, 35, 50, 70)):
    low, q1, q2, q3, high = box
    true = (q2 == 50, high == 50, (low, q1) == (15, 25), (q1, q3) == (35, 50), low == 25)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t)


def check(box=(15, 25, 35, 50, 70)):
    def share(a, b):                             # percent between two marks of the plot, else None
        return 25 * (box.index(b) - box.index(a)) if a in box and b in box else None
    true = (share(50, box[4]) == 50 and box[4] > 50, max(box) == 50, share(15, 25) == 25 and box[0] == 15,
            share(35, 50) == 50, min(box) == 25)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t)
