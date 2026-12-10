"""ข้อ 19 — oranges have the most smiley faces (5) (option 1).

The pictograph is {fruit: pictures}. The answer is the fruit with the most. ``check`` compares each fruit with every other."""

PARAMS = {'pics': {'ส้ม': 5, 'กล้วย': 3, 'แอปเปิล': 4}}
ANSWER = "ส้ม"
VARIANTS = [{'pics': {'ส้ม': 5, 'กล้วย': 7, 'แอปเปิล': 4}}, {'pics': {'ส้ม': 2, 'กล้วย': 3, 'แอปเปิล': 4}}, {'pics': {'ส้ม': 1, 'กล้วย': 6, 'แอปเปิล': 5}}]


def solve(pics={'ส้ม': 5, 'กล้วย': 3, 'แอปเปิล': 4}):
    best = max(pics.values())
    hits = [k for k, v in pics.items() if v == best]
    return hits[0] if len(hits) == 1 else None


def check(pics={'ส้ม': 5, 'กล้วย': 3, 'แอปเปิล': 4}):
    for k, v in pics.items():
        if all(v > w for j, w in pics.items() if j != k):
            return k
    return None
