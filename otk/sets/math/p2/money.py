"""เงิน

คณิตศาสตร์ · ป.2 · สสวท. พื้นฐาน
Indicators: ค 2.1 ป.2/*

Sets moved here from: math_apply_stage, math_chapters, math_pictures_p2.
"""

from __future__ import annotations

from random import Random

from otk.core.content import image, text
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sets._support.math_apply_stage import _nums
from otk.sets._support.math_chapters import P2, _distinct
from otk.sets._support.math_diagrams import _math_q
from otk.sets._support.math_gaps_shape_data import _choices
from otk.sets._support.math_m4 import maths
from otk.sets._support.math_p2 import _texts
from otk.sets._support.math_pictures import _near
from otk.sets._support.math_pictures_p2 import MONEY

PROVENANCE = Provenance("original")


def _and(parts: list[str]) -> str:
    """["a", "b", "c"] -> "a b และ c", the way the books list amounts."""
    return parts[0] if len(parts) == 1 else " ".join(parts[:-1]) + " และ" + parts[-1]


_MONEY_TOPIC = "เงิน"


_COINS = {1: "เหรียญหนึ่งบาท", 2: "เหรียญสองบาท", 5: "เหรียญห้าบาท", 10: "เหรียญสิบบาท"}


_NOTES = {20: "ธนบัตรยี่สิบบาท", 50: "ธนบัตรห้าสิบบาท", 100: "ธนบัตรหนึ่งร้อยบาท",
          500: "ธนบัตรห้าร้อยบาท"}


_SATANG = {25: "เหรียญยี่สิบห้าสตางค์", 50: "เหรียญห้าสิบสตางค์"}


def _pieces(value: int, count: int) -> str:
    """10, 3 -> 'เหรียญสิบบาท 3 เหรียญ'; 100, 2 -> 'ธนบัตรหนึ่งร้อยบาท 2 ฉบับ'."""
    if value in _NOTES:
        return f"{_NOTES[value]} {count} ฉบับ"
    return f"{_COINS[value]} {count} เหรียญ"


def _purse(rng: Random, kinds: int, hi: int) -> tuple[dict[int, int], int]:
    while True:
        purse = {v: rng.randint(1, 5) for v in sorted(rng.sample(sorted(_COINS | _NOTES), kinds),
                                                      reverse=True)}
        total = sum(v * n for v, n in purse.items())
        if total <= hi:
            return purse, total


def _baht(satang: int) -> str:
    b, s = divmod(satang, 100)
    if not s:
        return f"{b} บาท"
    return f"{s} สตางค์" if not b else f"{b} บาท {s} สตางค์"


@question_type("math.money_picture_p2", display_name={"th": "นับเงินจากภาพ"},
               level=P2, topic="เงิน")
class MoneyPictureP2(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        m = rng.choice(MONEY)
        img = image(m.asset_id, alt="ภาพเหรียญและธนบัตร")
        biggest = m.pieces[0][0]
        # Counting pieces; missing one piece of the largest kind; adding each
        # denomination once.
        wrongs = [m.count, m.total - biggest, m.total + biggest, sum(v for v, _ in m.pieces)]
        return _math_q([text("ในภาพมีเงินรวมกี่บาท"), img],
                       str(m.total), _near(m.total, *wrongs, lo=1), self.topic)


@question_type("math.money_count_p2", display_name={"th": "นับเงินเหรียญและธนบัตร"},
               level=P2, topic=_MONEY_TOPIC)
class MoneyCountP2(WordProblem):
    def expr(self, rng: Random):
        if rng.random() < 0.6:
            purse, total = _purse(rng, 3, 1000)
            p = rng.choice(_story.NAMES)
            listed = _and([_pieces(v, n) for v, n in purse.items()])
            biggest = max(purse)
            return MathDraw("", str(total), prompt=f"{p}มี{listed} {p}มีเงินรวมกี่บาท",
                            # One of each piece, the pieces counted, one piece
                            # too many or too few.
                            distractors=_story.keep(sum(purse), total + biggest, total - biggest,
                                                    sum(purse.values()), answer=total, lo=1))
        a, b = _story.names(rng, 2)
        while True:
            (pa, ta), (pb, tb) = _purse(rng, 2, 500), _purse(rng, 2, 500)
            if ta != tb:
                break
        diff = abs(ta - tb)
        return MathDraw("", str(diff),
                        prompt=(f"{a}มี{_and([_pieces(v, n) for v, n in pa.items()])} "
                                f"{b}มี{_and([_pieces(v, n) for v, n in pb.items()])} "
                                f"สองคนมีเงินต่างกันกี่บาท"),
                        distractors=_story.keep(ta + tb, max(ta, tb), min(ta, tb), diff + 10,
                                                answer=diff, lo=1))


@question_type("math.money_exchange_p2", display_name={"th": "การแลกเงิน"},
               level=P2, topic=_MONEY_TOPIC)
class MoneyExchangeP2(WordProblem):
    def expr(self, rng: Random):
        kind = rng.randrange(3)
        if kind == 0:
            note = rng.choice((20, 50, 100))
            coin = rng.choice([c for c in _COINS if note % c == 0 and note // c <= 50])
            k = rng.choice([k for k in (1, 2, 3) if k * note // coin <= 100])
            ans = k * note // coin
            return MathDraw("", str(ans),
                            prompt=(f"นำ{_NOTES[note]} {k} ฉบับ ไปแลกเป็น{_COINS[coin]}ทั้งหมด "
                                    f"จะได้{_COINS[coin]}กี่เหรียญ"),
                            # The amount itself, one note only, the wrong way round.
                            distractors=_story.keep(k * note, note // coin, k * coin, ans + k,
                                                    answer=ans, lo=1))
        if kind == 1:
            coin = rng.choice((5, 10))
            note = rng.choice([v for v in (20, 50, 100) if v % coin == 0])
            q = rng.choice([q for q in (1, 2, 3, 4) if q * note // coin <= 40])
            cnt = q * note // coin
            return MathDraw("", str(q),
                            prompt=(f"{rng.choice(_story.NAMES)}มี{_COINS[coin]} {cnt} เหรียญ "
                                    f"นำไปแลกเป็น{_NOTES[note]}ได้กี่ฉบับ"),
                            distractors=_story.keep(cnt * coin, cnt, q + 1, q * 2, answer=q, lo=1))
        if rng.random() < 0.5:
            coin, per = rng.choice(((50, 2), (25, 4)))
            n = per * rng.randint(1, 5)
            ans = n // per
            return MathDraw("", str(ans), prompt=f"{_SATANG[coin]} {n} เหรียญ รวมเป็นเงินกี่บาท",
                            # Counting coins as baht, satang as baht.
                            distractors=_story.keep(n, n * coin, n // 2 if per == 4 else n * 2,
                                                    ans + 1, answer=ans, lo=1))
        baht = rng.randint(2, 10)
        coin, per = rng.choice(((50, 2), (25, 4)))
        ans = baht * per
        return MathDraw("", str(ans),
                        prompt=f"นำเงิน {baht} บาท ไปแลกเป็น{_SATANG[coin]} จะได้กี่เหรียญ",
                        distractors=_story.keep(baht, baht * coin, baht * (6 - per), ans + per,
                                                answer=ans, lo=1))


@question_type("math.money_word_p2", display_name={"th": "โจทย์ปัญหาเกี่ยวกับเงิน (เปรียบเทียบและพอซื้อหรือไม่)"},
               level={"th": "ป.2"}, topic="เงิน")
class MoneyWordP2(QuestionType):
    def build(self, rng: Random, **params) -> GeneratedQuestion:
        who, other = _story.names(rng)
        kind = rng.randrange(3)
        if kind == 0:
            tens, fives, ones = rng.randint(1, 6), rng.randint(1, 6), rng.randint(1, 9)
            mine = 10 * tens + 5 * fives + ones
            notes = rng.randint(1, 4)
            theirs = 20 * notes + rng.choice((0, 5, 10))
            while theirs == mine:
                theirs += 5
            more, less = (who, other) if mine > theirs else (other, who)
            gap = abs(mine - theirs)
            extra = "" if theirs == 20 * notes else f" และเหรียญ 5 บาท {(theirs - 20 * notes) // 5} เหรียญ"
            stem = (f"{who}มีเหรียญ 10 บาท {tens} เหรียญ เหรียญ 5 บาท {fives} เหรียญ และเหรียญ 1 บาท {ones} เหรียญ "
                    f"{other}มีธนบัตร 20 บาท {notes} ใบ{extra} ใครมีเงินมากกว่า และมากกว่ากี่บาท")
            return _choices([text(stem)], f"{more} มากกว่า {gap} บาท",
                            [f"{less} มากกว่า {gap} บาท", f"{more} มากกว่า {gap + 5} บาท",
                             "มีเงินเท่ากัน", f"{more} มากกว่า {gap + 10} บาท"], self.topic)
        if kind == 1:
            price = rng.choice((45, 60, 75, 90, 120, 150))
            have = price - rng.choice((5, 10, 15, 20, 25))
            twenties = have // 20
            rest = have - 20 * twenties
            stem = (f"{who}มีธนบัตร 20 บาท {twenties} ใบ และเหรียญรวมกัน {rest} บาท "
                    f"ต้องการซื้อ{rng.choice(_story.TOYS)}ราคา {price} บาท ต้องมีเงินเพิ่มอีกกี่บาท")
            if rest == 0:
                stem = (f"{who}มีธนบัตร 20 บาท {twenties} ใบ ต้องการซื้อ{rng.choice(_story.TOYS)}ราคา {price} บาท "
                        f"ต้องมีเงินเพิ่มอีกกี่บาท")
            need = price - have
            return maths([text(stem)], str(need), _nums(need, have, price + have, need + 10, lo=1), self.topic)
        fifties, quarters = rng.randint(1, 8), rng.randint(1, 8)
        satang = 50 * fifties + 25 * quarters
        baht, left = divmod(satang, 100)
        right = f"{baht} บาท {left} สตางค์" if left else f"{baht} บาท"
        if baht == 0:
            right = f"{left} สตางค์"
        wrongs = [f"{fifties + quarters} บาท", f"{satang} บาท", f"{baht + 1} บาท {left} สตางค์" if left
                  else f"{baht + 1} บาท", f"{baht} บาท {(left + 25) % 100} สตางค์"]
        return _choices([text(f"{who}มีเหรียญ 50 สตางค์ {fifties} เหรียญ และเหรียญ 25 สตางค์ {quarters} เหรียญ "
                              f"รวมเป็นเงินเท่าใด")], right, wrongs, self.topic)


@question_type("math.baht_satang_p2", display_name={"th": "บอกจำนวนเงินเป็นบาทและสตางค์"},
               level=P2, topic=_MONEY_TOPIC)
class BahtSatangP2(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        baht = {v: rng.randint(1, 4) for v in sorted(rng.sample(sorted(_COINS), 2), reverse=True)}
        sat = {v: rng.randint(1, 3) for v in (50, 25)}
        whole = sum(v * n for v, n in baht.items())
        loose = sum(v * n for v, n in sat.items())
        total = whole * 100 + loose
        listed = _and([_pieces(v, n) for v, n in baht.items()]
                      + [f"{_SATANG[v]} {n} เหรียญ" for v, n in sat.items()])
        right = _baht(total)
        # The satang left uncarried, each satang coin counted as a baht, and
        # a coin miscounted either way.
        wrongs = _distinct(right,
                           f"{whole} บาท {loose} สตางค์" if loose >= 100 else _baht(total + 100),
                           _baht((whole + sum(sat.values())) * 100),
                           _baht(total - 25), _baht(total + 50), _baht(total - 50))
        return _texts([text(f"{listed} รวมเป็นเงินเท่าใด")], right, wrongs[:3], self.topic)


# ── More money (2026-11): change from a note, the total of three things, coins that make an amount,
# fifty-satang coins, and how much cheaper ──
from otk.core.registry import question_type  # noqa: E402
from otk.kit.math_problems import ChoiceType, WordProblem  # noqa: E402
from otk.sets._support.math_p2 import LEVEL  # noqa: E402

_GOODS_P2 = ("สมุด", "ปากกา", "ยางลบ", "ไม้บรรทัด", "กล่องดินสอ", "หนังสือนิทาน", "ลูกบอล", "ตุ๊กตา")


@question_type("math.change_from_note_p2", display_name={"th": "เงินทอนจากธนบัตร"},
               level=LEVEL, topic="เงิน")
class ChangeFromNoteP2(WordProblem):
    def expr(self, rng: Random):
        note = rng.choice((100, 500, 1000))
        price = rng.randint(note // 5, note - 5)
        right = note - price
        item = rng.choice(_GOODS_P2)
        p = rng.choice(_story.NAMES)
        prompt = f"{p}ซื้อ{item}ราคา {price} บาท จ่ายด้วยธนบัตรใบละ {note} บาท จะได้เงินทอนกี่บาท"
        # Added instead; ten off; the price itself.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(note + price, right + 10, right - 10, price, answer=right, lo=1))


@question_type("math.total_three_items_p2", display_name={"th": "ราคารวมของสามอย่าง"},
               level=LEVEL, topic="เงิน")
class TotalThreeItemsP2(WordProblem):
    def expr(self, rng: Random):
        x, y, z = rng.sample(_GOODS_P2, 3)
        a, b, c = rng.randint(5, 150), rng.randint(5, 150), rng.randint(5, 150)
        right = a + b + c
        prompt = f"ซื้อ{x}ราคา {a} บาท {y}ราคา {b} บาท และ{z}ราคา {c} บาท ต้องจ่ายเงินทั้งหมดกี่บาท"
        # Only two items; ten off either way.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(a + b, b + c, right + 10, right - 10, answer=right, lo=1))


@question_type("math.coins_make_amount_p2", display_name={"th": "เหรียญและธนบัตรชุดใดรวมได้ตามจำนวน"},
               level=LEVEL, topic="เงิน")
class CoinsMakeAmountP2(ChoiceType):
    _UNITS = (100, 50, 20, 10, 5, 2, 1)

    def compose(self, rng: Random):
        while True:
            picks = sorted(rng.sample(self._UNITS, 3), reverse=True)
            counts = [rng.randint(1, 3) for _ in picks]
            total = sum(u * c for u, c in zip(picks, counts))
            if total <= 300:
                break

        def say(us, cs):
            return " ".join(f"{'ธนบัตร' if u >= 20 else 'เหรียญ'} {u} บาท {c} {'ใบ' if u >= 20 else 'เหรียญ'}"
                            for u, c in zip(us, cs))
        right = say(picks, counts)
        # One piece more; one piece fewer; the two largest swapped in count.
        wrongs = [say(picks, [counts[0], counts[1], counts[2] + 1]),
                  say(picks, [counts[0], counts[1] + 1, counts[2]]),
                  say(picks, [counts[0] + 1, counts[1], counts[2]])]
        return f"เงินชุดใดรวมกันได้ {total} บาท", right, wrongs


@question_type("math.fifty_satang_p2", display_name={"th": "เหรียญ 50 สตางค์และ 25 สตางค์"},
               level=LEVEL, topic="เงิน")
class FiftySatangP2(WordProblem):
    def expr(self, rng: Random):
        coin = rng.choice((50, 25))
        per_baht = 100 // coin
        baht = rng.randint(2, 9)
        n = per_baht * baht
        prompt = f"เหรียญ {coin} สตางค์ {n} เหรียญ รวมเป็นเงินกี่บาท"
        # Each coin taken as a baht; the coins' satang as baht; half as many.
        return MathDraw("", str(baht), prompt=prompt,
                        distractors=_story.keep(n, n * coin // 10, baht * 2, baht + 1, answer=baht, lo=1))


@question_type("math.cheaper_by_p2", display_name={"th": "ราคาถูกกว่ากันกี่บาท"},
               level=LEVEL, topic="เงิน")
class CheaperByP2(WordProblem):
    def expr(self, rng: Random):
        item = rng.choice(_GOODS_P2)
        a = rng.randint(30, 300)
        b = rng.randint(10, a - 5)
        right = a - b
        prompt = f"{item}ที่ร้านแรกราคา {a} บาท ที่ร้านที่สองราคา {b} บาท ร้านที่สองถูกกว่ากี่บาท"
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(a + b, right + 10, right - 1, b, answer=right, lo=1))


@question_type("math.payment_from_change_p2", display_name={"th": "หาเงินที่จ่ายจากราคาและเงินทอน"},
               level=LEVEL, topic="เงิน")
class PaymentFromChangeP2(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4178-2-2567-2-3.pdf, ข้อ 8",))

    def expr(self, rng: Random):
        price, change = rng.randint(101, 449), rng.randint(51, 499)
        right = price + change
        return MathDraw("", str(right),
                        prompt=f"ซื้อหนังสือราคา {price} บาท ได้รับเงินทอน {change} บาท จ่ายเงินไปกี่บาท",
                        # Reverse change equation; ignore change; count change twice.
                        distractors=[str(abs(price - change)), str(price), str(price + 2 * change)],
                        hint=rf"{price} + {change} = {right}")


@question_type("math.purchase_from_change_p2", display_name={"th": "หาสินค้าที่ซื้อจากเงินที่เหลือ"},
               level=LEVEL, topic="เงิน")
class PurchaseFromChangeP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4178-2-2567-2-3.pdf, ข้อ 19",))

    def compose(self, rng: Random):
        goods = rng.sample(list(_GOODS_P2), 4)
        prices = rng.sample(range(101, 450), 4)
        have = rng.randint(max(prices) + 50, 999)
        chosen = rng.randrange(4)
        left = have - prices[chosen]
        listed = " ".join(f"{g}ราคา {p} บาท" for g, p in zip(goods, prices))
        return (f"มีเงิน {have} บาท {listed} ซื้อสินค้าเพียง 1 อย่างแล้วเหลือเงิน {left} บาท ซื้อสินค้าใด",
                goods[chosen],
                # Each distractor is a different purchase with a different balance.
                [g for i, g in enumerate(goods) if i != chosen])


@question_type("math.compare_sale_prices_p2", display_name={"th": "เปรียบเทียบราคาหลังหักส่วนลด"},
               level=LEVEL, topic="เงิน")
class CompareSalePricesP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4178-2-2567-2-3.pdf, ข้อ 20",))

    def compose(self, rng: Random):
        net_a, gap = rng.randint(201, 650), rng.randint(1, 40)
        net_b = net_a + rng.choice((-1, 1)) * gap
        discount_a, discount_b = rng.randint(51, 199), rng.randint(51, 199)
        price_a, price_b = net_a + discount_a, net_b + discount_b
        cheap, dear = ("ก", "ข") if net_a < net_b else ("ข", "ก")
        return (f"ร้าน ก ขายกระเป๋าราคา {price_a} บาท ลด {discount_a} บาท "
                f"ร้าน ข ขายกระเป๋ารุ่นเดียวกันราคา {price_b} บาท ลด {discount_b} บาท "
                "หลังลดราคา ร้านใดถูกกว่า และถูกกว่ากี่บาท",
                f"ร้าน {cheap} ถูกกว่า {gap} บาท",
                # Reverse comparison; add the two discounts; add net prices.
                [f"ร้าน {dear} ถูกกว่า {gap} บาท",
                 f"ร้าน {cheap} ถูกกว่า {discount_a + discount_b} บาท",
                 f"ร้าน {cheap} ถูกกว่า {net_a + net_b} บาท"])


# ── Salesian ป.2 word-problem midterm 4172 (1/2565), 2026-12 ──
from otk.core import content as _content  # noqa: E402
from otk.kit import math_problems as _mp  # noqa: E402


class _Hinted(_mp.ChoiceType):
    HINT = ""

    def build(self, rng, **params):
        question = super().build(rng, **params)
        question.hint = [_content.text(self.HINT)]
        return question


@question_type("math.price_after_discount_p2", display_name={"th": "ราคาหลังลดและราคาก่อนลด"}, level={"th": "ป.2"}, topic="เงิน")
class PriceAfterDiscountP2(_Hinted):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-2/4172-2-2565-1-3.pdf, ข้อ 18",))
    HINT = "ลดราคา หมายถึงจ่ายน้อยลง: ราคาที่จ่าย = ราคาเดิม − ส่วนที่ลด และราคาเดิม = ราคาที่จ่าย + ส่วนที่ลด"

    def compose(self, rng):
        thing = rng.choice(("ของเล่น", "กระเป๋า", "รองเท้า", "หมวก", "ตุ๊กตา"))
        paying = rng.random() < 0.5
        while True:
            d = rng.randint(12, 95)
            if paying:
                price = rng.randint(120, 900)
                answer = price - d
                # Added the discount; took a second ten off after borrowing;
                # took off only the tens of the discount.
                wrongs = [price + d, answer - 10, price - d // 10 * 10]
                ok = d % 10 > price % 10
            else:
                price = rng.randint(100, 880)
                answer = price + d
                # Subtracted the discount; carried two tens instead of one;
                # added only the tens of the discount.
                wrongs = [price - d, answer + 10, price + d // 10 * 10]
                ok = price % 10 + d % 10 >= 10
            if ok and answer <= 999 and len({answer, *wrongs}) == 4:
                break
        if paying:
            stem = f"{thing}ชิ้นหนึ่งราคา {price} บาท คนขายลดราคาให้ {d} บาท ต้องจ่ายเงินกี่บาท"
        else:
            stem = f"ซื้อ{thing}ชิ้นหนึ่ง คนขายลดราคาให้ {d} บาท จึงจ่ายเงินไป {price} บาท เดิม{thing}ราคากี่บาท"
        label = lambda v: f"{v} บาท"
        return stem, label(answer), [label(v) for v in wrongs]
