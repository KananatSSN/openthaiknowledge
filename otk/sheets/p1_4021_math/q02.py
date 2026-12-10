"""ข้อ 2 — scores 8, 5 and 6 rank อุ้ม 1st, แอน 2nd and อาร์ม 3rd (option 2).

The answer is the person in place k when ranked from the highest score. ``check`` removes the top scorer k − 1 times."""

PARAMS = {'scores': {'อุ้ม': 8, 'อาร์ม': 5, 'แอน': 6}, 'k': 3}
ANSWER = "อาร์ม"
VARIANTS = [{'k': 1}, {'k': 2}, {'scores': {'อุ้ม': 4, 'อาร์ม': 9, 'แอน': 6}}]


def solve(scores={'อุ้ม': 8, 'อาร์ม': 5, 'แอน': 6}, k=3):
    order = sorted(scores, key=lambda p: -scores[p])
    return order[k - 1]


def check(scores={'อุ้ม': 8, 'อาร์ม': 5, 'แอน': 6}, k=3):
    left = dict(scores)
    for _ in range(k - 1):
        del left[max(left, key=left.get)]
    return max(left, key=left.get)
