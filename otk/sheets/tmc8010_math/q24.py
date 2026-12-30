"""ข้อ 24 — The digits lack 3 from 99999: there are 35 numbers, 16 of them before those from 97000 on. The next are 97899 and, as number 18, 97989.

``check`` lists the numbers; s is the 42."""
PARAMS = {'s': 42}
ANSWER = 97989
VARIANTS = [{'s': 43}]


def solve(s=42):
    miss = 45 - s
    r = range(miss + 1)
    nums = sorted(99999 - int(f'{a}{b}{c}{d}{miss - a - b - c - d}') for a in r for b in r for c in r for d in r if a + b + c + d <= miss)
    n = len(nums)
    return (nums[(n - 1) // 2] + nums[n // 2]) / 2


def check(s=42):
    data = [n for n in range(10000, 100000) if sum(map(int, str(n))) == s]
    while len(data) > 2:
        data = data[1:-1]
    return sum(data) / len(data)
