"""ข้อ 25 — The two children are 3 together and the aunt 42.

``check`` tries the ages; t is the 45."""
PARAMS = {'t': 45}
ANSWER = 2
VARIANTS = [{'t': 57}]


def solve(t=45):
    both = (t + 3 - 30) // 6
    return (both + 1) // 2


def check(t=45):
    for ann in range(1, 60):
        young = ann - 1
        aunt = t - ann - young
        if aunt + 3 == 5 * (ann + 3 + young + 3):
            return ann
    return None

