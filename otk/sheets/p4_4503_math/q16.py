"""ข้อ 16 — 90 sets of a 780-baht desk and a 375-baht chair cost 103,950 baht (option 4).

The answer is the total cost. ``check`` prices desks and chairs separately."""

PARAMS = {'desk': 780, 'chair': 375, 'sets': 90}
ANSWER = 103950
VARIANTS = [{'sets': 80}, {'chair': 425}, {'desk': 650, 'chair': 290, 'sets': 45}]


def solve(desk=780, chair=375, sets=90):
    return (desk + chair) * sets


def check(desk=780, chair=375, sets=90):
    return desk * sets + chair * sets
