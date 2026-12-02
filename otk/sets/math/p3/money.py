"""เงิน

คณิตศาสตร์ · ป.3 · สสวท. พื้นฐาน
Indicators: ค 2.1 ป.3/*

Sets moved here from: math, math_number, math_p3, math_pictures_extra.
"""

from __future__ import annotations

from random import Random

from otk.core.content import image, text
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sets._support.math_diagrams import _math_q
from otk.sets._support.math_p2 import _maths, _texts
from otk.sets._support.math_p3 import LEVEL
from otk.sets._support.math_pictures import _near
from otk.sets._support.math_pictures_p2 import MONEY

PROVENANCE = Provenance("original")


_GOODS = [("สมุด", 12), ("ดินสอ", 5), ("ยางลบ", 8), ("ไม้บรรทัด", 15),
          ("ปากกา", 10), ("กบเหลาดินสอ", 20), ("แฟ้ม", 25), ("กระเป๋าดินสอ", 45)]


_PAYMENTS = tuple(m for m in MONEY if m.total >= 20)


@question_type("math.money_total", display_name={"th": "รวมราคาสินค้า"},
               level={"th": "ป.3"}, topic="เงิน")
class MoneyTotal(WordProblem):
    def expr(self, rng: Random, count_lo: int = 2, count_hi: int = 6):
        (name_a, price_a), (name_b, price_b) = rng.sample(_GOODS, 2)
        qa, qb = rng.randint(count_lo, count_hi), rng.randint(count_lo, count_hi)
        total = qa * price_a + qb * price_b
        return MathDraw(
            "", str(total),
            prompt=(f"ซื้อ{name_a} {qa} ชิ้น ราคาชิ้นละ {price_a} บาท "
                    f"และ{name_b} {qb} ชิ้น ราคาชิ้นละ {price_b} บาท "
                    "รวมเป็นเงินกี่บาท"),
            distractors=[str(qa * price_b + qb * price_a),
                         str(price_a + price_b),
                         str((qa + qb) * (price_a + price_b))])


@question_type("math.baht_satang_p3",
               display_name={"th": "บาทและสตางค์"},
               level=LEVEL, topic="เงิน")
class BahtSatangP3(QuestionType):
    invent_numbers = True  # computed answer: near values on the short side cannot be right
    def build(self, rng: Random) -> GeneratedQuestion:
        baht = rng.randint(1, 99)
        satang = rng.choice((25, 50, 75))
        kind = rng.randrange(4)
        if kind == 0:
            ans = 100 * baht + satang
            return _maths([text(f"{baht} บาท {satang} สตางค์ เท่ากับกี่สตางค์")], str(ans),
                          _story.keep(10 * baht + satang, baht + satang, 100 * baht,
                                      1000 * baht + satang, answer=ans), self.topic)
        if kind == 1:
            right = f"{baht}.{satang} บาท"
            return _texts([text(f"{baht} บาท {satang} สตางค์ เขียนเป็นจำนวนเงินแบบมีจุดได้อย่างไร")],
                          right, [f"{baht}.{satang // 10} บาท", f"{satang}.{baht:02d} บาท",
                                  f"{baht}{satang} บาท", f"{baht}.0{satang // 25} บาท"],
                          self.topic)
        if kind == 2:
            n = 2 * rng.randint(2, 20)
            return _maths([text(f"เหรียญห้าสิบสตางค์ {n} เหรียญ รวมเป็นเงินกี่บาท")], str(n // 2),
                          _story.keep(n * 50, n, n * 5, n // 2 + 1, answer=n // 2), self.topic)
        n = 4 * rng.randint(2, 12)
        return _maths([text(f"เหรียญยี่สิบห้าสตางค์ {n} เหรียญ รวมเป็นเงินกี่บาท")], str(n // 4),
                      _story.keep(n * 25, n // 2, n, n // 4 + 1, answer=n // 4), self.topic)


@question_type("math.income_expense_record_p3",
               display_name={"th": "บันทึกรายรับรายจ่าย"},
               level=LEVEL, topic="เงิน")
class IncomeExpenseRecordP3(WordProblem):
    _IN = ("แม่ให้เงิน", "คุณยายให้เงิน", "ขายขวดพลาสติกได้", "ช่วยงานบ้านได้ค่าขนม")
    _OUT = ("ซื้อสมุด", "ซื้อขนม", "ซื้อดินสอสี", "ค่ารถ", "ทำบุญ", "ซื้อหนังสือนิทาน")

    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        balance = 0
        lines, income, expense = [], 0, 0
        for day in range(1, rng.randint(4, 6) + 1):
            if day == 1 or balance < 15 or (rng.random() < 0.4 and balance < 150):
                amount = rng.choice(range(20, 210, 10))
                lines.append(f"วันที่ {day}  รายรับ  {rng.choice(self._IN)} {amount} บาท")
                balance += amount
                income += amount
            else:
                amount = rng.randint(5, max(6, balance - 1))
                lines.append(f"วันที่ {day}  รายจ่าย  {rng.choice(self._OUT)} {amount} บาท")
                balance -= amount
                expense += amount
        record = f"บันทึกรายรับรายจ่ายของ{p}\n" + "\n".join(lines)
        ask = rng.randrange(3)
        if ask == 0 or not expense:
            return MathDraw("", str(balance), prompt=f"{record}\n{p}มีเงินคงเหลือกี่บาท",
                            distractors=_story.keep(income + expense, income, balance + 10,
                                                    expense, answer=balance, lo=0))
        if ask == 1:
            return MathDraw("", str(expense), prompt=f"{record}\n{p}มีรายจ่ายรวมกี่บาท",
                            distractors=_story.keep(income, balance, expense + 10, expense - 5,
                                                    answer=expense, lo=1))
        return MathDraw("", str(income), prompt=f"{record}\n{p}มีรายรับรวมกี่บาท",
                        distractors=_story.keep(expense, balance, income + 10, income - 20,
                                                answer=income, lo=1))


@question_type("math.change_picture_p3", display_name={"th": "หาเงินทอนจากเงินในภาพ"},
               level={"th": "ป.3"}, topic="เงิน")
class ChangePictureP3(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        m = rng.choice(_PAYMENTS)
        price = rng.randint(max(1, m.total // 3), m.total - 1)
        change = m.total - price
        img = image(m.asset_id, alt="ภาพเหรียญและธนบัตร")
        # Answering with the money shown; adding; a coin off.
        return _math_q([text(f"ภาพคือเงินที่จ่ายไปทั้งหมด ซื้อของราคา {price} บาท ได้เงินทอนกี่บาท"), img],
                       str(change), _near(change, m.total, m.total + price, change + 1, change + 5,
                                          lo=1), self.topic)


@question_type("math.make_change",
               display_name={"th": "การทอนเงิน"}, level={"th": "ป.3"},
               topic="เงิน")
class MakeChange(WordProblem):
    _ITEMS = ("ขนม", "นม", "สมุด", "ดินสอสี", "ไอศกรีม", "หนังสือการ์ตูน", "ของเล่น",
              "ข้าวผัด", "น้ำผลไม้")

    def expr(self, rng: Random):
        paid = rng.choice([20, 50, 100, 500, 1000])
        price = rng.randint(max(5, paid // 10), paid - 1)
        change = paid - price
        p = rng.choice(_story.NAMES)
        item = rng.choice(self._ITEMS)
        if paid >= 100 and rng.random() < 0.4:
            # Two things at once: add first, then take from the note.
            first = rng.randint(1, price - 1)
            other = rng.choice([x for x in self._ITEMS if x != item])
            prompt = (f"{p}ซื้อ{item}ราคา {first} บาท และ{other}ราคา {price - first} บาท "
                      f"จ่ายด้วยธนบัตรใบละ {paid} บาท จะได้เงินทอนกี่บาท")
            wrongs = [paid - first, price, change + 10, change - 1]
        else:
            prompt = rng.choice((
                f"ซื้อ{item}ราคา {price} บาท จ่ายด้วยธนบัตรใบละ {paid} บาท ได้เงินทอนเท่าใด?",
                f"{p}จ่ายเงิน {paid} บาท เพื่อซื้อ{item}ราคา {price} บาท "
                f"แม่ค้าต้องทอนเงินให้{p}กี่บาท",
            ))
            wrongs = [price, paid + price, change + 10, change - 1]
        return MathDraw("", str(change), prompt=prompt,
                        distractors=_story.keep(*wrongs, answer=change, lo=1))


@question_type("math.money_change_left", display_name={"th": "ซื้อของแล้วเหลือเงินเท่าไร"},
               level={"th": "ป.3"}, topic="เงิน")
class MoneyChangeLeft(WordProblem):
    def expr(self, rng: Random, note_lo: int = 100, note_hi: int = 500):
        note = rng.choice([n for n in (100, 200, 500, 1000)
                           if note_lo <= n <= note_hi] or [100])
        name, price = rng.choice(_GOODS)
        qty = rng.randint(2, max(2, min(12, note // (price * 2))))
        spent = price * qty
        return MathDraw(
            "", str(note - spent),
            prompt=(f"มีเงิน {note} บาท ซื้อ{name} {qty} ชิ้น ชิ้นละ {price} บาท "
                    "จะเหลือเงินกี่บาท"),
            distractors=[str(spent), str(note + spent), str(note - price)])


# ── More money (2026-11): the price of one, buying several, saving day by day, and adding baht and satang ──
from otk.core.registry import question_type  # noqa: E402
from otk.kit.math_problems import ChoiceType, WordProblem  # noqa: E402
from otk.sets._support.math_p3 import LEVEL  # noqa: E402

_GOODS_P3 = ("สมุด", "ปากกา", "กล่องดินสอ", "หนังสือนิทาน", "ลูกบอล", "ขวดน้ำ", "หมวก", "ถุงเท้า")


@question_type("math.unit_price_p3", display_name={"th": "ราคาต่อชิ้น"},
               level=LEVEL, topic="เงิน")
class UnitPriceP3(WordProblem):
    def expr(self, rng: Random):
        n, each = rng.randint(2, 9), rng.randint(5, 120)
        total = n * each
        item = rng.choice(_GOODS_P3)
        prompt = f"ซื้อ{item} {n} ชิ้น ราคารวม {total} บาท {item}ราคาชิ้นละกี่บาท"
        # Multiplied instead; subtracted; one off.
        return MathDraw("", str(each), prompt=prompt,
                        distractors=_story.keep(total * n, total - n, each + 1, each - 1, answer=each, lo=1))


@question_type("math.buy_several_p3", display_name={"th": "ซื้อของหลายชิ้นต้องจ่ายเท่าใด"},
               level=LEVEL, topic="เงิน")
class BuySeveralP3(WordProblem):
    def expr(self, rng: Random):
        n, each = rng.randint(2, 9), rng.randint(15, 499)
        right = n * each
        item = rng.choice(_GOODS_P3)
        prompt = f"ซื้อ{item} {n} ชิ้น ชิ้นละ {each} บาท ต้องจ่ายเงินกี่บาท"
        # Added instead; one item more or fewer.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(n + each, (n + 1) * each, (n - 1) * each, right + 10, answer=right, lo=1))


@question_type("math.daily_saving_p3", display_name={"th": "ออมเงินทุกวัน"},
               level=LEVEL, topic="เงิน")
class DailySavingP3(WordProblem):
    def expr(self, rng: Random):
        per, days = rng.choice((5, 10, 15, 20, 25)), rng.randint(7, 31)
        right = per * days
        p = rng.choice(_story.NAMES)
        prompt = f"{p}ออมเงินวันละ {per} บาท ทุกวันเป็นเวลา {days} วัน {p}มีเงินออมกี่บาท"
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(per + days, per * (days - 1), per * (days + 1), right + 10,
                                                answer=right, lo=1))


@question_type("math.baht_satang_add_p3", display_name={"th": "บวกจำนวนเงินที่มีบาทและสตางค์"},
               level=LEVEL, topic="เงิน")
class BahtSatangAddP3(ChoiceType):
    def compose(self, rng: Random):
        a = rng.randint(5, 80) * 100 + rng.choice((25, 50, 75))
        b = rng.randint(5, 80) * 100 + rng.choice((25, 50, 75))
        total = a + b

        def say(s: int) -> str:
            baht, st = divmod(s, 100)
            return f"{baht} บาท {st} สตางค์" if st else f"{baht} บาท"
        x, y = rng.sample(("ขนม", "นม", "ผลไม้", "ขนมปัง", "ไอศกรีม"), 2)
        # Satang not carried into baht; a baht off; the satang added as baht.
        no_carry = f"{a // 100 + b // 100} บาท {(a % 100 + b % 100)} สตางค์"
        wrongs = [no_carry, say(total + 100), say(total - 100), say(total + 50)]
        return f"ซื้อ{x} {say(a)} และ{y} {say(b)} รวมเป็นเงินเท่าใด", say(total), \
            [w for w in dict.fromkeys(wrongs) if w != say(total)]


@question_type("math.buy_several_satang_p3", display_name={"th": "ซื้อหลายชิ้นในราคาที่มีบาทและสตางค์"},
               level=LEVEL, topic="เงิน")
class BuySeveralSatangP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-3/4357-3-2567-2-3.pdf, ข้อ 15",))

    def compose(self, rng: Random):
        count = rng.randint(2, 9)
        price = rng.randint(20, 490) * 100 + rng.choice((25, 50, 75))
        total = price * count
        def say(cents):
            baht, satang = divmod(cents, 100)
            return f"{baht} บาท {satang} สตางค์"
        # Multiply the baht but keep only one item's satang; buy one too few;
        # an extra baht. All options use normalized units and the same format.
        wrongs = [say((price // 100) * count * 100 + price % 100),
                  say(price * (count - 1)), say(total + 100), say(price * (count + 1))]
        return (f"ซื้อชุดกีฬา {count} ชุด ราคาชุดละ {say(price)} ต้องจ่ายเงินทั้งหมดเท่าไร",
                say(total), list(dict.fromkeys(wrongs)))


@question_type("math.money_purse_comparison_p3", display_name={"th": "รวมและเปรียบเทียบเงินจากธนบัตรและเหรียญ"},
               level=LEVEL, topic="เงิน")
class MoneyPurseComparisonP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-3/4358-3-2567-2-2.pdf, ข้อ 4–5",))

    def compose(self, rng: Random):
        names = ("มาย", "มิ้น", "แมน", "แนน")
        data, totals = [], {}
        for name, quarters in zip(names, rng.sample(range(1, 41), 4)):
            note = rng.choice((20, 50, 100))
            whole, small = divmod(quarters, 4)
            count = 100 // note
            totals[name] = note * count * 100 + whole * 100 + small * 25
            data.append(f"{name}: ธนบัตร {note} บาท {count} ฉบับ เหรียญ 1 บาท {whole} เหรียญ "
                        f"เหรียญ 25 สตางค์ {small} เหรียญ")
        if rng.randrange(3) == 0:
            target = rng.choice(names)
            cents = totals[target]
            def amount(value):
                return f"{value // 100}.{value % 100:02d} บาท"
            # Omit the small coins, confuse satang with baht, or add a baht.
            return (" ; ".join(data) + f" {target}มีเงินรวมกี่บาท", amount(cents),
                    [amount(cents - 25), amount(cents + 100), amount(cents + 2500)])
        most = rng.choice((False, True))
        right = (max if most else min)(names, key=totals.get)
        return (" ; ".join(data) + f" ใครมีเงิน{'มาก' if most else 'น้อย'}ที่สุด", right,
                [name for name in names if name != right])


@question_type("math.money_odd_purse_p3", display_name={"th": "หากลุ่มเหรียญที่มีค่าต่างจากกลุ่มอื่น"},
               level=LEVEL, topic="เงิน")
class MoneyOddPurseP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-3/4358-3-2567-2-2.pdf, ข้อ 3",))

    def compose(self, rng: Random):
        whole, small = 20 * rng.randint(5, 15), rng.randint(1, 3)
        odd, delta = rng.randrange(4), rng.choice((-1, 1))
        labels, values = [], []
        for i, coin in enumerate((1, 2, 5, 10)):
            exchange = rng.randrange(3)
            count = whole // coin - exchange
            quarters = small + 4 * coin * exchange + (delta if i == odd else 0)
            labels.append(f"เหรียญ {coin} บาท {count} เหรียญ และเหรียญ 25 สตางค์ {quarters} เหรียญ")
            values.append(coin * count * 100 + quarters * 25)
        right = next(label for label, value in zip(labels, values) if values.count(value) == 1)
        return "กลุ่มเหรียญข้อใดมีค่าต่างจากอีกสามกลุ่ม", right, [x for x in labels if x != right]


@question_type("math.satang_ledger_query_p3", display_name={"th": "วิเคราะห์บัญชีรายรับรายจ่ายที่มีสตางค์"},
               level=LEVEL, topic="เงิน")
class SatangLedgerQueryP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-3/4358-3-2567-2-2.pdf, ข้อ 6–9",))

    @staticmethod
    def money(cents):
        return f"{cents // 100}.{cents % 100:02d}"

    def compose(self, rng: Random):
        a, b, c = (100 * rng.randint(100, 300) for _ in range(3))
        e = [25 * rng.randint(20, 120) for _ in range(5)]
        rows = [(1, "แม่ให้เงิน", "รับ", a), (1, "ซื้อนม", "จ่าย", e[0]),
                (2, "แม่ให้เงิน", "รับ", b), (2, "ซื้อขนม", "จ่าย", e[1]),
                (2, "ซื้อกล่องดินสอ", "จ่าย", e[2]), (3, "พ่อให้เงิน", "รับ", c),
                (3, "ซื้อไอศกรีม", "จ่าย", e[3]), (3, "ซื้อขนม", "จ่าย", e[4])]
        income, expense = a + b + c, sum(e)
        day2, net, difference = e[1] + e[2], income - expense, abs(a + b - c)
        questions = [("วันที่ 2 มีรายจ่ายรวมกี่บาท", day2),
                     ("เมื่อครบ 3 วัน มีเงินคงเหลือกี่บาท", net),
                     ("แม่กับพ่อให้เงินรวมต่างกันกี่บาท", difference),
                     ("ตลอด 3 วัน มีรายรับรวมกี่บาท", income)]
        question, answer = rng.choice(questions)
        # Misread a single row, omit a day, or confuse income, expense and balance.
        pool = [e[0], a, a + b, income, expense, day2, net, difference, a - e[0], b, c]
        wrongs = [v for v in dict.fromkeys(pool) if v != answer]
        data = " ; ".join(f"{day} | {name} | {kind} | {self.money(value)}"
                          for day, name, kind, value in rows)
        return ("เริ่มต้นมีเงิน 0 บาท บัญชี (วัน | รายการ | รับหรือจ่าย | จำนวนบาท): " + data + " " + question,
                self.money(answer) + " บาท", [self.money(v) + " บาท" for v in wrongs])


# ── Salesian ป.3 word-problem final 4345 (2/2565), 2026-12 ──
_P3_4345 = "openthaiknowledge-bank/mathematics/level/primary-3/4345-3-2565-2-3.pdf"


def _baht_satang(satang: int) -> str:
    baht, rest = divmod(satang, 100)
    return f"{baht:,} บาท {rest} สตางค์" if rest else f"{baht:,} บาท"


def _balanced(rng: Random, answer: int, below, above):
    """Three wrong values with a drawn number below the answer, or None."""
    below = [v for v in dict.fromkeys(below) if 0 < v < answer]
    above = [v for v in dict.fromkeys(above) if v > answer]
    counts = [k for k in (1, 2) if k <= len(below) and 3 - k <= len(above)]
    if not counts:
        return None
    k = rng.choice(counts)
    return below[:k] + above[:3 - k]


class _HintedMoneyP3(ChoiceType):
    HINT = ""

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question


@question_type("math.subtract_baht_satang_p3", display_name={"th": "ลบเงินบาทและสตางค์ที่มีการกระจาย"}, level={"th": "ป.3"}, topic="เงิน")
class SubtractBahtSatangP3(_HintedMoneyP3):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4345}, ข้อ 14, 21",))
    HINT = "ลบสตางค์ก่อน ถ้าลบไม่พอให้กระจาย 1 บาทเป็น 100 สตางค์ แล้วจึงลบบาทที่เหลือ"

    def compose(self, rng: Random):
        while True:
            a = rng.randint(1200, 9999) * 100 + rng.choice((0, 25, 50))
            b = rng.randint(300, a // 100 - 300) * 100 + rng.choice((25, 50, 75))
            if a % 100 >= b % 100:
                continue
            answer = a - b
            # Below: a baht borrowed twice; the satang left off; a ten-baht slip.
            # Above: the smaller satang taken from the larger with no borrowing;
            # the borrowed baht never taken off; the ten-baht slip the other way.
            no_borrow = (a // 100 - b // 100) * 100 + (b % 100 - a % 100)
            wrongs = _balanced(rng, answer, [answer - 100, answer // 100 * 100, answer - 1000],
                               [no_borrow, answer + 100, answer + 1000])
            if wrongs:
                break
        who = rng.choice(("เก่ง", "ฝ้าย", "ภูมิ"))
        stem = rng.choice((
            "{w}มีเงิน {a} ซื้อของใช้ส่วนตัว {b} {w}เหลือเงินเท่าไร",
            "ค่าไฟฟ้าและค่าน้ำประปารวมกัน {a} เป็นค่าไฟฟ้า {b} ค่าน้ำประปาเท่าไร",
        ))
        return stem.format(w=who, a=_baht_satang(a), b=_baht_satang(b)), _baht_satang(answer), \
            [_baht_satang(v) for v in wrongs]


@question_type("math.share_bill_satang_p3", display_name={"th": "แบ่งจ่ายเงินที่มีสตางค์คนละเท่า ๆ กัน"}, level={"th": "ป.3"}, topic="เงิน")
class ShareBillSatangP3(_HintedMoneyP3):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4345}, ข้อ 15",))
    HINT = "หารบาทก่อน บาทที่เหลือเปลี่ยนเป็นสตางค์ (1 บาท = 100 สตางค์) รวมกับสตางค์เดิม แล้วหารต่อ"

    def compose(self, rng: Random):
        while True:
            people = rng.randint(3, 9)
            each = rng.randint(45, 400) * 100 + rng.choice((25, 50, 75))
            total = each * people
            if total % 100 == 0:
                continue
            # Below: the satang dropped from the share; a ten-baht slip in the
            # long division; a one-baht slip. Above: only the baht divided, with
            # the bill's satang copied on unchanged; the slips the other way.
            copied = total // 100 // people * 100 + total % 100
            wrongs = _balanced(rng, each, [each // 100 * 100, each - 1000, each - 100],
                               [copied, each + 1000, each + 100])
            if wrongs:
                break
        money = lambda v: f"{v // 100:,}.{v % 100:02d} บาท"
        return (f"นักท่องเที่ยว {people} คน รับประทานอาหารร่วมกันเป็นเงิน {money(total)} "
                "แบ่งจ่ายคนละเท่า ๆ กัน ต้องจ่ายคนละเท่าไร", money(each), [money(v) for v in wrongs])
