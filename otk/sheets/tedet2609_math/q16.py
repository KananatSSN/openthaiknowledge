"""ข้อ 16 — Six rainy days: one dark and one light picture. The answer is the option number.

``check`` takes the other days from 28; w is the weather (S sun, C cloud, T storm, R rain), o lists dark and light pictures."""
PARAMS = {'w': 'SSCTRRTRRSSCRCSSSCCTTRSSSCSS', 'o': ((0, 1), (0, 5), (1, 0), (2, 0), (1, 1))}
ANSWER = 5
VARIANTS = [{'w': 'SSCTRRTRRSSCSCSSSCCTTRSSSCSS', 'o': ((0, 1), (2, 1), (1, 0), (2, 0), (1, 1))}]


def solve(w='SSCTRRTRRSSCRCSSSCCTTRSSSCSS', o=((0, 1), (0, 5), (1, 0), (2, 0), (1, 1))):
    return o.index(divmod(w.count('R'), 5)) + 1


def check(w='SSCTRRTRRSSCRCSSSCCTTRSSSCSS', o=((0, 1), (0, 5), (1, 0), (2, 0), (1, 1))):
    assert len(w) == 28
    rain = 28 - sum(ch in 'SCT' for ch in w)
    return [5 * a + b == rain for a, b in o].index(True) + 1

