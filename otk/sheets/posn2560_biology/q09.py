"""Q9: which statement about making acetyl CoA from pyruvate is wrong? The one
that says FADH2 is made (ข): the step gives NADH and CO2 only.

The generator counts the products for a number of glucose or pyruvate molecules.
Answers are (NADH, FADH2, CO2)."""


def solve(pyruvates=1):
    return pyruvates, 0, pyruvates


def check(pyruvates=1):
    """Balance carbon, then electrons, over pyruvate -> acetyl group + CO2.

    A carbon compound CcHhOo (neutral acid) holds 4c + h - 2o electrons.
    Pyruvic acid C3H4O3 is split by water into acetic acid C2H4O2 and CO2.
    """
    def held(c, h, o):
        return 4 * c + h - 2 * o
    carbon_dioxide = 3 - 2
    lost = held(3, 4, 3) - held(2, 4, 2) - carbon_dioxide * held(1, 0, 2)
    # Pyruvate dehydrogenase hands its electrons on to NAD+, two at a time.
    return pyruvates * lost // 2, 0, pyruvates * carbon_dioxide


PARAMS = {"pyruvates": 1}
VARIANTS = [{"pyruvates": 2}, {"pyruvates": 6}, {"pyruvates": 14}]
ANSWER = solve(**PARAMS)
