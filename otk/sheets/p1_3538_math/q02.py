"""ข้อ 2 — 20 points over 10 questions is 2 points a question, so 12 points is 6 right answers (option 1).

The answer is score ÷ (full marks ÷ questions). ``check`` adds a question's points until the score is reached."""

PARAMS = {'score': 12, 'full': 20, 'qs': 10}
ANSWER = 6
VARIANTS = [{'score': 16}, {'full': 30, 'score': 18}, {'full': 40, 'qs': 10, 'score': 28}]


def solve(score=12, full=20, qs=10):
    q, r = divmod(score * qs, full)
    return q if r == 0 else None


def check(score=12, full=20, qs=10):
    each = full // qs
    k, t = 0, 0
    while t < score:
        t += each
        k += 1
    return k if t == score else None
