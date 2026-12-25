"""หลักการนับเบื้องต้น

คณิตศาสตร์ · ม.4 · สสวท. พื้นฐาน
Indicators: ค 3.2 ม.4/1

Sets moved here from: math_gaps_secondary.
"""

from __future__ import annotations

import math
from random import Random

from otk.core.provenance import Provenance
from otk.core.registry import question_type
from otk.kit import story as _story
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sets._support.math_gaps_secondary import _num

PROVENANCE = Provenance("original")


_COUNT_TOPIC = "หลักการนับเบื้องต้น"


@question_type("math.add_or_multiply_m4", display_name={"th": "หลักการบวกและหลักการคูณ"},
               level={"th": "ม.4"}, topic=_COUNT_TOPIC)
class AddOrMultiplyM4(WordProblem):
    """The same numbers, told once as a choice between ways (add) and once as
    one step after another (multiply). Mixing the two is the mistake."""

    def expr(self, rng: Random):
        m, n = rng.randint(2, 7), rng.randint(2, 7)
        kind = rng.randrange(4)
        if kind == 0:
            return MathDraw("", str(m + n), prompt=(
                f"การเดินทางจากเมือง A ไปเมือง B ไปได้โดยรถโดยสาร {m} เส้นทาง หรือโดยรถไฟ {n} เส้นทาง "
                f"จะเดินทางจาก A ไป B ได้กี่วิธี"),
                distractors=_story.keep(m * n, m + n + 1, max(m, n), answer=m + n, lo=1))
        if kind == 1:
            return MathDraw("", str(m * n), prompt=(
                f"จากเมือง A ไปเมือง B มีถนน {m} สาย และจากเมือง B ไปเมือง C มีถนน {n} สาย "
                f"เดินทางจาก A ไป C โดยผ่าน B ได้กี่วิธี"),
                distractors=_story.keep(m + n, m * n + m, m * n - 1, answer=m * n, lo=1))
        if kind == 2:
            k = rng.randint(2, 5)
            return MathDraw("", str(m * n * k), prompt=(
                f"ร้านอาหารมีข้าว {m} แบบ กับข้าว {n} แบบ และเครื่องดื่ม {k} แบบ "
                f"ถ้าสั่งอย่างละหนึ่ง จะสั่งอาหารได้กี่ชุด"),
                distractors=_story.keep(m + n + k, m * n + k, m * n, answer=m * n * k, lo=1))
        digits = rng.randint(3, 4)
        choices = rng.randint(5, 9)
        value = math.perm(choices, digits)
        return MathDraw("", _num(value), prompt=(
            f"มีบัตรตัวเลข {choices} ใบ เขียนเลขโดดต่างกันใบละหนึ่งตัว (ไม่มี 0) "
            f"นำมาเรียงเป็นจำนวน {digits} หลักโดยไม่ใช้บัตรซ้ำ ได้กี่จำนวน"),
            distractors=[_num(int(v)) for v in
                         _story.keep(choices ** digits, choices * digits, math.comb(choices, digits),
                                     answer=value, lo=1)])


@question_type("math.arrange_in_row_m4", display_name={"th": "การจัดเรียงสิ่งของที่แตกต่างกันเป็นแถว"},
               level={"th": "ม.4"}, topic=_COUNT_TOPIC)
class ArrangeInRowM4(WordProblem):
    def expr(self, rng: Random):
        n = rng.randint(4, 7)
        kind = rng.randrange(3)
        things = rng.choice(("นักเรียน", "หนังสือ", "ตุ๊กตา", "รถของเล่น"))
        if kind == 0:
            value = math.factorial(n)
            prompt = f"จัด{things}ที่แตกต่างกัน {n} ชิ้นเรียงเป็นแถวได้กี่แบบ" if things != "นักเรียน" \
                else f"จัดนักเรียน {n} คนยืนเรียงแถวถ่ายรูปได้กี่แบบ"
            wrongs = [n * n, math.factorial(n - 1), n * (n - 1)]
        elif kind == 1:
            value = math.factorial(n - 1)
            prompt = f"จัดนักเรียน {n} คนยืนเรียงแถว โดยให้หัวหน้าห้องยืนหัวแถวเสมอ ได้กี่แบบ"
            wrongs = [math.factorial(n), n * (n - 1), math.factorial(n) - 1]
        else:
            r = rng.randint(2, n - 1)
            value = math.perm(n, r)
            prompt = f"เลือกนักเรียน 2 คนจาก {n} คน มาเป็นประธานและรองประธาน ได้กี่แบบ" \
                if r == 2 else f"เลือกนักเรียน {r} คนจาก {n} คน มายืนเรียงแถวหน้ากระดาน ได้กี่แบบ"
            wrongs = [math.comb(n, r), n ** r, math.factorial(n)]
        return MathDraw("", _num(value), prompt=prompt,
                        distractors=[_num(int(v)) for v in _story.keep(*wrongs, answer=value, lo=1)])


@question_type("math.choose_group_m4", display_name={"th": "การเลือกสิ่งของโดยไม่คำนึงถึงลำดับ"},
               level={"th": "ม.4"}, topic=_COUNT_TOPIC)
class ChooseGroupM4(WordProblem):
    def expr(self, rng: Random):
        n, r = rng.randint(5, 10), rng.randint(2, 4)
        if rng.random() < 0.5:
            value = math.comb(n, r)
            prompt = rng.choice((
                f"เลือกตัวแทน {r} คนจากนักเรียน {n} คน ไปแข่งขันเป็นทีม ได้กี่วิธี",
                f"มีหนังสือต่างกัน {n} เล่ม เลือกยืม {r} เล่ม ได้กี่วิธี",
                f"ร้านมีท็อปปิงไอศกรีม {n} ชนิด เลือกใส่ {r} ชนิดที่ต่างกัน ได้กี่แบบ",
                f"มีจุด {n} จุดบนวงกลม เลือก {r} จุดมาเป็นจุดยอดของรูปหลายเหลี่ยม ได้กี่รูป"
                if r >= 3 else f"มีจุด {n} จุดบนวงกลม ลากส่วนของเส้นตรงเชื่อมจุดทีละ 2 จุด ได้กี่เส้น",
            ))
            wrongs = [math.perm(n, r), n * r, math.comb(n, r - 1)]
        else:
            value = math.comb(n - 1, r - 1)
            prompt = f"เลือกตัวแทน {r} คนจากนักเรียน {n} คน โดยต้องมีหัวหน้าห้องอยู่ในทีมด้วย ได้กี่วิธี"
            wrongs = [math.comb(n, r), math.comb(n - 1, r), math.perm(n - 1, r - 1)]
        return MathDraw("", str(value), prompt=prompt,
                        distractors=_story.keep(*wrongs, answer=value, lo=1))

from fractions import Fraction  # noqa: E402
from math import comb, factorial  # noqa: E402

from otk.core.provenance import Provenance  # noqa: E402
from otk.core.registry import question_type  # noqa: E402
from otk.kit.math_problems import WordProblem  # noqa: E402
from otk.kit.math_problems import frac_tex  # noqa: E402
from otk.sets._support.math_m4 import M4 as LEVEL  # noqa: E402


def _nz4(rng: Random, lo: int, hi: int) -> int:
    return rng.choice((1, -1)) * rng.randint(lo, hi)


def _tk4(*values: str, answer: str) -> list[str]:
    """Distinct TeX distractors, the answer left out."""
    return [v for v in dict.fromkeys(values) if v != answer]


def _fk4(*values, answer: Fraction) -> list[str]:
    """Distinct fraction distractors as TeX, the answer left out."""
    return _tk4(*(frac_tex(Fraction(v)) for v in values), answer=frac_tex(answer))


def _pt4(x, y) -> str:
    return f"({frac_tex(Fraction(x))}, {frac_tex(Fraction(y))})"


def _nk4(*values: int, answer: int, lo: int | None = None) -> list[str]:
    """Distinct whole-number distractors, the answer (and values below lo) left out."""
    return _tk4(*(str(v) for v in values if lo is None or v >= lo), answer=str(answer))

# ── More counting (2026-11): outfits, codes with repeats, numbers with no repeated digit, even numbers,
# handshakes, a round trip on different roads, and two people side by side ──


@question_type("math.outfits_m4", display_name={"th": "แต่งตัวได้กี่แบบ"}, level=LEVEL, topic="หลักการนับเบื้องต้น")
class OutfitsM4(WordProblem):
    def expr(self, rng: Random):
        a, b, c = rng.randint(2, 6), rng.randint(2, 6), rng.randint(2, 5)
        right = a * b * c
        prompt = f"มีเสื้อ {a} ตัว กางเกง {b} ตัว และรองเท้า {c} คู่ แต่งตัวโดยใส่อย่างละหนึ่งชิ้นได้กี่แบบ"
        # Added instead of multiplied; two kinds only.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_nk4(a + b + c, a * b, a * b + c, right + a, answer=right, lo=1))


@question_type("math.codes_with_repeats_m4", display_name={"th": "รหัสที่ใช้ตัวเลขซ้ำได้"}, level=LEVEL,
               topic="หลักการนับเบื้องต้น")
class CodesWithRepeatsM4(WordProblem):
    def expr(self, rng: Random):
        k = rng.randint(2, 4)
        repeat = rng.random() < 0.5
        right = 10 ** k if repeat else factorial(10) // factorial(10 - k)
        rule = "ใช้เลขโดดซ้ำกันได้" if repeat else "ไม่ใช้เลขโดดซ้ำกัน"
        prompt = f"สร้างรหัสผ่าน {k} หลักจากเลขโดด 0 ถึง 9 โดย{rule} ได้ทั้งหมดกี่รหัส"
        other = factorial(10) // factorial(10 - k) if repeat else 10 ** k
        # The other rule; ten times the length; choosing without order.
        return MathDraw("", f"{right:,}".replace(",", "{,}"), prompt=prompt,
                        distractors=[f"{v:,}".replace(",", "{,}") for v in dict.fromkeys((other, 10 * k, comb(10, k), 9 ** k))
                                     if v != right])


@question_type("math.numbers_no_repeat_m4", display_name={"th": "จำนวนที่สร้างจากเลขโดดไม่ซ้ำกัน (มี 0)"},
               level=LEVEL, topic="หลักการนับเบื้องต้น")
class NumbersNoRepeatM4(WordProblem):
    def expr(self, rng: Random):
        n = rng.randint(4, 8)
        k = rng.choice((3, 4)) if n >= 5 else 3
        digits = ", ".join(str(d) for d in range(n + 1))
        right = n * factorial(n) // factorial(n - k + 1)
        prompt = f"ใช้เลขโดด {digits} สร้างจำนวน {k} หลักที่เลขโดดไม่ซ้ำกัน ได้กี่จำนวน"
        # 0 allowed in front; digits allowed to repeat; one fewer digit.
        return MathDraw("", f"{right:,}".replace(",", "{,}"), prompt=prompt,
                        distractors=[f"{v:,}".replace(",", "{,}")
                                     for v in dict.fromkeys((factorial(n + 1) // factorial(n + 1 - k), n * (n + 1) ** (k - 1),
                                                             factorial(n) // factorial(n - k), right + n)) if v != right])


@question_type("math.even_numbers_count_m4", display_name={"th": "นับจำนวนคู่ที่สร้างจากเลขโดดไม่ซ้ำกัน"},
               level=LEVEL, topic="หลักการนับเบื้องต้น")
class EvenNumbersCountM4(WordProblem):
    def expr(self, rng: Random):
        n = rng.randint(5, 9)
        evens = n // 2
        right = evens * (n - 1) * (n - 2)
        digits = ", ".join(str(d) for d in range(1, n + 1))
        prompt = f"ใช้เลขโดด {digits} สร้างจำนวนคู่สามหลักที่เลขโดดไม่ซ้ำกัน ได้กี่จำนวน"
        # Any number at all; repeats allowed in the front two; odd numbers instead.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_nk4(n * (n - 1) * (n - 2), evens * n * n, (n - evens) * (n - 1) * (n - 2),
                                         right + evens, answer=right, lo=1))


@question_type("math.handshakes_m4", display_name={"th": "จับมือกันทุกคู่ได้กี่ครั้ง"}, level=LEVEL,
               topic="หลักการนับเบื้องต้น")
class HandshakesM4(WordProblem):
    def expr(self, rng: Random):
        n = rng.randint(4, 25)
        right = n * (n - 1) // 2
        prompt = f"มีคน {n} คน ทุกคนจับมือกับคนอื่นคนละหนึ่งครั้ง จะมีการจับมือทั้งหมดกี่ครั้ง"
        # Each handshake counted twice; n squared; n times n less one... less one.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_nk4(n * (n - 1), n * n, (n - 1) * (n - 2) // 2, right + n, answer=right, lo=1))


@question_type("math.round_trip_routes_m4", display_name={"th": "ไปกลับโดยไม่ใช้ทางเดิม"}, level=LEVEL,
               topic="หลักการนับเบื้องต้น")
class RoundTripRoutesM4(WordProblem):
    def expr(self, rng: Random):
        a, b = rng.randint(2, 5), rng.randint(2, 5)
        right = a * b * (a - 1) * (b - 1)
        prompt = (f"จากเมือง A ไปเมือง B มีถนน {a} สาย จากเมือง B ไปเมือง C มีถนน {b} สาย "
                  "เดินทางจาก A ไป C แล้วกลับมา A โดยไม่ใช้ถนนสายเดิมเลย ได้กี่วิธี")
        # One way only; the roads reused; added instead.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_nk4(a * b, (a * b) ** 2, a + b, a * b * (a + b - 2), answer=right, lo=1))


@question_type("math.side_by_side_m4", display_name={"th": "นั่งเรียงแถวโดยสองคนนั่งติดกัน"}, level=LEVEL,
               topic="หลักการนับเบื้องต้น")
class SideBySideM4(WordProblem):
    def expr(self, rng: Random):
        n = rng.randint(4, 7)
        right = 2 * factorial(n - 1)
        p, q = _story.names(rng)
        prompt = f"คน {n} คนรวมทั้ง{p}และ{q} นั่งเรียงแถวหน้ากระดาน โดย{p}กับ{q}ต้องนั่งติดกัน จัดได้กี่แบบ"
        # The pair not swapped; everyone free; the pair kept apart.
        return MathDraw("", f"{right:,}".replace(",", "{,}"), prompt=prompt,
                        distractors=[f"{v:,}".replace(",", "{,}") for v in
                                     dict.fromkeys((factorial(n - 1), factorial(n), factorial(n) - right, 2 * factorial(n - 2)))
                                     if v != right])


# ── Whole-number solutions of ax + by = c (2026-12) ──

def positive_solutions(a: int, b: int, c: int) -> list[tuple[int, int]]:
    """Every (x, y) with ax + by = c and x, y ≥ 1, by running through the dearer item's count y."""
    return [((c - b * y) // a, y) for y in range(1, (c - a) // b + 1) if (c - b * y) % a == 0]


def _pool_two_prices() -> list[tuple[int, int, int]]:
    return [(a, b, c) for a in range(2, 9) for b in range(a + 1, 13) if math.gcd(a, b) == 1
            for c in range(60, 301) if 3 <= len(positive_solutions(a, b, c)) <= 12]


_TWO_PRICES = _pool_two_prices()


@question_type("math.linear_solution_count_m4", display_name={"th": "นับวิธีซื้อของสองราคาให้พอดีเงิน"},
               level={"th": "ม.4"}, topic=_COUNT_TOPIC)
class LinearSolutionCountM4(WordProblem):
    """Count (or bound) the positive whole-number solutions of ax + by = c by running through y."""
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/upper-secondary/91-PAT1-.-.-62.pdf, ข้อ 13",
        "openthaiknowledge-bank/mathematics/level/upper-secondary/90-PAT1-.-.-61.pdf, ข้อ 41"))

    def expr(self, rng: Random):
        a, b, c = rng.choice(_TWO_PRICES)
        sols = positive_solutions(a, b, c)
        story = (f"ลูกอมรสนมราคาเม็ดละ {a} บาท และลูกอมรสน้ำผึ้งราคาเม็ดละ {b} บาท ต้องการซื้อลูกอมทั้งสองรส "
                 f"รสละอย่างน้อย 1 เม็ด เป็นเงิน {c} บาทพอดี ")
        totals = [x + y for x, y in sols]
        kind = rng.choice(("count", "count", "most", "least"))
        if kind == "count":
            n = len(sols)
            zero = (c % a == 0) + (c % b == 0)
            # One flavour alone allowed; the last or first case missed; every count of the dearer one taken.
            pool = (n + zero, n - 1, n + 1, (c - a) // b)
            return MathDraw("", str(n), prompt=story + "จะซื้อได้ทั้งหมดกี่วิธี", variant="count",
                            distractors=_story.keep(*pool, answer=n, lo=1)[:3])
        best = max(totals) if kind == "most" else min(totals)
        # The money divided by one price; the next case along; the other extreme.
        near = sorted(totals, reverse=kind == "most")[1]
        pool = (c // a if kind == "most" else c // b, near, min(totals) if kind == "most" else max(totals))
        word = "มากที่สุด" if kind == "most" else "น้อยที่สุด"
        return MathDraw("", str(best), prompt=story + f"จะได้ลูกอมรวมกัน{word}กี่เม็ด", variant=kind,
                        distractors=_story.keep(*pool, answer=best, lo=1)[:3])


def rows_no_neighbours_alike(counts: tuple[int, ...], last: int = -1) -> int:
    """Rows using exactly ``counts`` beads of each colour with no two neighbours of one colour."""
    if not any(counts):
        return 1
    return sum(rows_no_neighbours_alike(counts[:i] + (c - 1,) + counts[i + 1:], i)
               for i, c in enumerate(counts) if c and i != last)


def _pool_bead_rows() -> list[tuple[int, int, int]]:
    return [(r, g, w) for w in range(1, 6) for g in range(1, 5) for r in range(1, g + 1)
            if 5 <= r + g + w <= 9 and w <= r + g and rows_no_neighbours_alike((r, g, w)) >= 5]


_BEAD_ROWS = _pool_bead_rows()


@question_type("math.adjacent_colour_rows_m4", display_name={"th": "เรียงลูกแก้วโดยสีที่ติดกันต้องต่างกัน"},
               level={"th": "ม.4"}, topic=_COUNT_TOPIC)
class AdjacentColourRowsM4(WordProblem):
    """Count rows in which neighbouring beads differ in colour, with fixed numbers of each colour or a free choice."""
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/upper-secondary/89-PAT1-.-.-60.pdf, ข้อ 32",))

    def expr(self, rng: Random):
        if rng.random() < 0.6:
            r, g, w = rng.choice(_BEAD_ROWS)
            ans = rows_no_neighbours_alike((r, g, w))
            fact = math.factorial
            plain = fact(r + g + w) // (fact(r) * fact(g) * fact(w))
            others = fact(r + g) // (fact(r) * fact(g))
            # Only the white beads kept apart; the neighbour rule forgotten; all beads told apart.
            pool = (others * math.comb(r + g + 1, w), plain, ans * fact(r) * fact(g) * fact(w), plain - ans)
            stem = (f"มีลูกแก้วขนาดเท่ากัน เป็นสีแดง {r} ลูก สีเขียว {g} ลูก และสีขาว {w} ลูก "
                    f"ลูกแก้วสีเดียวกันเหมือนกันทุกประการ นำลูกแก้วทั้ง {r + g + w} ลูกมาเรียงเป็นแถวตรง "
                    f"โดยลูกแก้วสองลูกที่อยู่ติดกันต้องมีสีต่างกัน จะเรียงได้ทั้งหมดกี่วิธี")
            return MathDraw("", str(ans), prompt=stem, variant="fixed",
                            distractors=_story.keep(*pool, answer=ans, lo=1)[:3])
        c, n = rng.choice([(c, n) for c in range(3, 9) for n in range(3, 8) if c * (c - 1) ** (n - 1) <= 3000])
        ans = c * (c - 1) ** (n - 1)
        # The neighbour rule forgotten; one choice fewer at the first place too; no colour used twice at all.
        pool = (c ** n, (c - 1) ** n, math.perm(c, n), c * (c - 1) * (n - 1))
        stem = (f"มีสีให้เลือก {c} สี ต้องการทาสีช่อง {n} ช่องที่เรียงเป็นแถวตรง ช่องละ 1 สี ใช้สีซ้ำได้ "
                f"แต่ช่องที่อยู่ติดกันต้องมีสีต่างกัน จะทาสีได้ทั้งหมดกี่วิธี")
        return MathDraw("", str(ans), prompt=stem, variant="free",
                        distractors=_story.keep(*pool, answer=ans, lo=1)[:3])


def digit_rows_within(n: int, bounds: tuple[tuple[int, int], ...]) -> int:
    """n-place rows of digits in which digit i appears between ``bounds[i][0]`` and ``bounds[i][1]`` times."""
    if not bounds:
        return int(n == 0)
    lo, hi = bounds[0]
    return sum(math.comb(n, j) * digit_rows_within(n - j, bounds[1:]) for j in range(lo, min(hi, n) + 1))


@question_type("math.digit_condition_numbers_m4", display_name={"th": "นับจำนวนที่กำหนดว่าเลขโดดปรากฏกี่หลัก"},
               level={"th": "ม.4"}, topic=_COUNT_TOPIC)
class DigitConditionNumbersM4(WordProblem):
    """Count n-digit numbers by how often a digit appears: cases by that count, or the opposite count."""
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/upper-secondary/86-PAT1-.-.-58.pdf, ข้อ 38",))

    def expr(self, rng: Random):
        comb = math.comb
        kind = rng.choice(("bounds", "bounds", "exact", "least"))
        if kind == "bounds":
            n = rng.randint(4, 7)
            m = rng.randint(1, n - 3)
            a, b, c = rng.sample((1, 2, 3), 3)
            ans = digit_rows_within(n, ((1, n), (1, n), (0, m)))
            # "At most" read as "exactly"; the two "at least" conditions dropped; "at most" dropped; every number.
            pool = (digit_rows_within(n, ((1, n), (1, n), (m, m))), digit_rows_within(n, ((0, n), (0, n), (0, m))),
                    digit_rows_within(n, ((1, n), (1, n), (0, n))), 3 ** n)
            stem = (f"สร้างจำนวน {n} หลักจากเลขโดด 1, 2, 3 โดยใช้เลขโดดซ้ำได้ ให้มีเลข {a} อย่างน้อย 1 หลัก "
                    f"มีเลข {b} อย่างน้อย 1 หลัก และมีเลข {c} อย่างมาก {m} หลัก จะสร้างได้ทั้งหมดกี่จำนวน")
        else:
            k, n = rng.randint(3, 6), rng.randint(4, 6)
            r, d = rng.randint(2, n - 2), rng.randint(1, k)
            exact = comb(n, r) * (k - 1) ** (n - r)
            if kind == "exact":
                ans, word = exact, "พอดี"
                # Places for the digit not chosen; the other places may repeat it; "at least" counted instead.
                pool = ((k - 1) ** (n - r), comb(n, r) * k ** (n - r),
                        digit_rows_within(n, ((r, n),) + ((0, n),) * (k - 1)), k ** n - exact)
            else:
                ans, word = digit_rows_within(n, ((r, n),) + ((0, n),) * (k - 1)), "อย่างน้อย"
                # Only "exactly"; the rest filled freely, so numbers are counted twice; the opposite count.
                pool = (exact, comb(n, r) * k ** (n - r), k ** n - ans, k ** (n - r))
            stem = (f"สร้างจำนวน {n} หลักจากเลขโดด {', '.join(str(i) for i in range(1, k + 1))} โดยใช้เลขโดดซ้ำได้ "
                    f"ให้มีเลข {d} {word} {r} หลัก จะสร้างได้ทั้งหมดกี่จำนวน")
        return MathDraw("", str(ans), prompt=stem, variant=kind,
                        distractors=_story.keep(*pool, answer=ans, lo=1)[:3])


def triples_weighted(p: int, n: int, lo: int) -> int:
    """Whole-number (a, b, c), each at least ``lo``, with pa + b + c = n."""
    # for each a, b runs from lo to what is left with c = lo
    return sum(n - p * a - 2 * lo + 1 for a in range(lo, (n - 2 * lo) // p + 1))


def triples_tied(k: int, m: int, n: int, lo: int = 1) -> int:
    """Whole-number (a, b, c), each at least ``lo``, with a = kb and a + b + mc ≤ n."""
    return sum((n - (k + 1) * b) // m - lo + 1 for b in range(lo, (n - m * lo) // (k + 1) + 1))


@question_type("math.integer_triples_count_m4", display_name={"th": "นับสามสิ่งอันดับของจำนวนเต็มตามสมการและอสมการ"},
               level={"th": "ม.4"}, topic=_COUNT_TOPIC)
class IntegerTriplesCountM4(WordProblem):
    """Count whole-number triples by running through the variable with the largest coefficient."""
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/upper-secondary/78-PAT1-.-.-54.pdf, ข้อ 24",
        "openthaiknowledge-bank/mathematics/level/upper-secondary/79-PAT1-.-.-55.pdf, ข้อ 41"))

    def expr(self, rng: Random):
        if rng.random() < 0.5:
            p, lo = rng.randint(2, 5), rng.randint(0, 1)
            n = rng.randint(2 * p + 3, 4 * p + 6)
            ans = triples_weighted(p, n, lo)
            kind = "จำนวนเต็มบวก" if lo else "จำนวนเต็มที่ไม่เป็นลบ"
            # Zero allowed or shut out by mistake; the coefficient ignored; one case missed.
            pool = (triples_weighted(p, n, 1 - lo), triples_weighted(1, n, lo), ans - (n - p * lo - 2 * lo + 1),
                    (n - 2 * lo) // p + 1 - lo)
            stem = (f"ให้ a, b และ c เป็น{kind} ที่สอดคล้องกับ {p}a + b + c = {n} "
                    f"จำนวนสามสิ่งอันดับ (a, b, c) ทั้งหมดเท่ากับเท่าใด")
            return MathDraw("", str(ans), prompt=stem, variant="equation",
                            distractors=_story.keep(*pool, answer=ans, lo=1)[:3])
        k, m = rng.randint(2, 6), rng.randint(2, 5)
        n = rng.randint(2 * (k + 1) + m, 5 * (k + 1) + m)
        ans = triples_tied(k, m, n)
        # Zero allowed; ≤ read as <; a counted as (k − 1)b in the sum; only the values of b counted.
        pool = (triples_tied(k, m, n, 0), triples_tied(k, m, n - 1), triples_tied(k - 1, m, n), (n - m) // (k + 1))
        stem = (f"ให้ a, b และ c เป็นจำนวนเต็มบวก ที่สอดคล้องกับ a = {k}b และ a + b + {m}c ≤ {n} "
                f"จำนวนสามสิ่งอันดับ (a, b, c) ทั้งหมดเท่ากับเท่าใด")
        return MathDraw("", str(ans), prompt=stem, variant="bound",
                        distractors=_story.keep(*pool, answer=ans, lo=1)[:3])
