"""เวลา

คณิตศาสตร์ · ป.2 · สสวท. พื้นฐาน
Indicators: ค 2.1 ป.2/*

Sets moved here from: math, math_diagrams, math_number, math_p2.
"""

from __future__ import annotations

from random import Random

from otk.core.content import text
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import ChoiceType, MathDraw, WordProblem
from otk.sets._support.math_diagrams import CLOCK_ALT, CLOCKS, _img, _text_q
from otk.sets._support.math_p2 import LEVEL, _texts, clock

PROVENANCE = Provenance("original")


def _clock_text(h: int, m: int) -> str:
    return f"{h}.{m:02d} น."


def said(h: int, m: int) -> str:
    """8, 5 -> 8 นาฬิกา 5 นาที."""
    return f"{h} นาฬิกา" + (f" {m} นาที" if m else "")


@question_type("math.clock_read_p2", display_name={"th": "อ่านเวลาจากหน้าปัดนาฬิกา"},
               level={"th": "ป.2"}, topic="เวลา")
class ClockReadP2(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        c = rng.choice(CLOCKS)
        h, m = c.h, c.m
        # Hands swapped, the hour hand read as the next hour, the long hand's
        # number read as minutes.
        swapped = _clock_text(m // 5 or 12, (h % 12) * 5)
        wrongs = [swapped, _clock_text(h % 12 + 1, m) if m >= 30 else _clock_text((h - 2) % 12 + 1, m),
                  _clock_text(h, m // 5) if m // 5 != m else _clock_text(h, (m + 30) % 60),
                  _clock_text(h, (m + 30) % 60), _clock_text(h, (m + 5) % 60),
                  _clock_text(h % 12 + 1, (m + 5) % 60)]
        return _text_q([text("นาฬิกาบอกเวลาเท่าใด"), _img(c.asset_id, CLOCK_ALT)],
                       _clock_text(h, m), wrongs, self.topic)


@question_type("math.time_notation_p2",
               display_name={"th": "การอ่านและเขียนบอกเวลา (นาฬิกา นาที)"},
               level=LEVEL, topic="เวลา")
class TimeNotationP2(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        h = rng.randint(6, 18)
        m = rng.choice(range(5, 60, 5))
        kind = rng.randrange(3)
        if kind == 0:
            # Hour and minute swapped, one hour off, 5 minutes written as .5.
            wrongs = [f"{m}.{h:02d} น.", clock(h + 1, m),
                      f"{h}.{m} น." if m < 10 else clock(h, 60 - m), clock(h - 1, m)]
            return _texts([text(f"เวลา {said(h, m)} เขียนแบบใด")], clock(h, m),
                          [w for w in dict.fromkeys(wrongs) if w != clock(h, m)], self.topic)
        if kind == 1:
            wrongs = [said(m, h) if m <= 23 else said(h, 60 - m), said(h + 1, m),
                      said(h - 1, m), said(h, (m + 30) % 60)]
            return _texts([text(f"เวลา {clock(h, m)} อ่านว่าอย่างไร")], said(h, m),
                          [w for w in dict.fromkeys(wrongs) if w != said(h, m)], self.topic)
        # Hands of a 12-hour face: the short hand sits between two numbers.
        h12 = (h - 1) % 12 + 1
        mark = m // 5
        return _texts(
            [text(f"เข็มสั้นของนาฬิกาอยู่ระหว่างเลข {h12} กับ {h12 % 12 + 1} "
                  f"เข็มยาวชี้ที่เลข {mark} นาฬิกาบอกเวลาเท่าใด")],
            clock(h12, m),
            # The number under the long hand read as minutes comes first.
            [w for w in dict.fromkeys([clock(h12, mark), clock(h12 % 12 + 1, m),
                                       clock(mark, h12 * 5 % 60),
                                       clock(h12, (m + 30) % 60)])
             if w != clock(h12, m)],
            self.topic)


@question_type("math.calendar_weekday",
               display_name={"th": "อ่านปฏิทิน: หาวันในสัปดาห์"}, level={"th": "ป.2"},
               topic="เวลา")
class CalendarWeekday(ChoiceType):
    _DAYS = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]

    def compose(self, rng: Random):
        d = rng.randint(1, 21)
        wday = rng.choice(self._DAYS)
        stem = (f"ถ้าวันที่ {d} เป็นวัน{wday} แล้ววันที่ {d + 7} เป็นวันอะไร?")
        return stem, wday, [x for x in self._DAYS if x != wday]


@question_type("math.hours_minutes_p2",
               display_name={"th": "ชั่วโมงและนาที"},
               level=LEVEL, topic="เวลา")
class HoursMinutesP2(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        kind = rng.randrange(3)
        if kind == 0:
            h, m = rng.randint(1, 3), rng.choice(range(5, 60, 5))
            ans = 60 * h + m
            return MathDraw("", str(ans),
                            prompt=f"{h} ชั่วโมง {m} นาที เท่ากับกี่นาที",
                            # A hundred minutes to the hour is the slip to catch.
                            distractors=_story.keep(100 * h + m, h + m, 60 * h, ans + 60,
                                                    answer=ans))
        if kind == 1:
            h, m = rng.randint(1, 2), rng.choice(range(5, 60, 5))
            total = 60 * h + m
            return MathDraw("", str(m),
                            prompt=f"{total} นาที เท่ากับ {h} ชั่วโมงกับอีกกี่นาที",
                            distractors=_story.keep(total - 100 * h, total - 60, m + 10,
                                                    total, answer=m, lo=1))
        a, b = rng.choice(range(15, 60, 5)), rng.choice(range(15, 60, 5))
        activity = rng.choice(("ทำการบ้าน", "อ่านหนังสือ", "ช่วยแม่ทำงานบ้าน", "เล่นดนตรี"))
        return MathDraw("", str(a + b),
                        prompt=(f"{p}{activity}ช่วงเช้า {a} นาที และช่วงเย็น {b} นาที "
                                f"รวม{activity}กี่นาที"),
                        distractors=_story.keep(abs(a - b), a + b + 10, a + b - 5, 60,
                                                answer=a + b, lo=1))


@question_type("math.time_to_hour",
               display_name={"th": "อ่านเวลา: อีกกี่นาทีถึงชั่วโมงถัดไป"},
               level={"th": "ป.2"}, topic="เวลา")
class TimeToHour(WordProblem):
    def expr(self, rng: Random):
        h = rng.randint(1, 12)
        m = rng.choice(range(5, 60, 5))
        p = rng.choice(_story.NAMES)
        prompt = rng.choice((
            f"เวลา {h} นาฬิกา {m} นาที อีกกี่นาทีจะถึง {h + 1} นาฬิกาพอดี?",
            f"ตอนนี้เป็นเวลา {h} นาฬิกา {m} นาที การแข่งขันจะเริ่มเวลา {h + 1} นาฬิกาตรง "
            f"อีกกี่นาทีการแข่งขันจะเริ่ม",
            f"{p}ออกจากบ้านเวลา {h} นาฬิกา {m} นาที และถึงบ้านคุณยายเวลา {h + 1} นาฬิกาพอดี "
            f"{p}ใช้เวลาเดินทางกี่นาที",
        ))
        return MathDraw(
            "", str(60 - m), prompt=prompt,
            distractors=[str(m), str(60 + m), str(30 - m)])


@question_type("math.time_elapsed", display_name={"th": "เวลาผ่านไปกี่นาที"},
               level={"th": "ป.2"}, topic="เวลา")
class TimeElapsed(WordProblem):
    def expr(self, rng: Random, minutes_lo: int = 20, minutes_hi: int = 150):
        start_h = rng.randint(7, 16)
        start_m = rng.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
        span = rng.randrange(minutes_lo, minutes_hi, 5)
        total = start_h * 60 + start_m + span
        end_h, end_m = divmod(total, 60)
        s, e = f"{start_h:02d}:{start_m:02d}", f"{end_h:02d}:{end_m:02d}"
        p = rng.choice(_story.NAMES)
        prompt = rng.choice((
            f"เริ่มอ่านหนังสือเวลา {s} น. และเลิกอ่านเวลา {e} น. ใช้เวลาอ่านหนังสือกี่นาที",
            f"{p}เริ่มทำการบ้านเวลา {s} น. และทำเสร็จเวลา {e} น. {p}ใช้เวลาทำการบ้านกี่นาที",
            f"รถโดยสารออกจากสถานีเวลา {s} น. และถึงปลายทางเวลา {e} น. ใช้เวลาเดินทางกี่นาที",
            f"ภาพยนตร์เรื่องหนึ่งเริ่มฉายเวลา {s} น. และจบเวลา {e} น. ภาพยนตร์เรื่องนี้ยาวกี่นาที",
        ))
        return MathDraw(
            "", str(span), prompt=prompt,
            # Reading the clock difference as a decimal is the classic error.
            distractors=[str((end_h - start_h) * 100 + (end_m - start_m)),
                         str(span + 60), str(abs(span - 60) or 5)])


# ── More time (2026-11): the time after some minutes, the time before, the months, and weeks as days ──
from otk.core.registry import question_type  # noqa: E402
from otk.kit.math_problems import ChoiceType, WordProblem  # noqa: E402
from otk.sets._support.math_p2 import LEVEL  # noqa: E402

_MONTHS = ("มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน", "กรกฎาคม", "สิงหาคม",
           "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม")
_MONTH_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def _clock_p2(total: int) -> str:
    h, m = divmod(total % (24 * 60), 60)
    return f"{h}.{m:02d} น."


@question_type("math.time_after_p2", display_name={"th": "เวลาหลังจากผ่านไปกี่นาที"},
               level=LEVEL, topic="เวลา")
class TimeAfterP2(ChoiceType):
    def compose(self, rng: Random):
        start = rng.randint(7, 16) * 60 + rng.choice((0, 5, 10, 15, 20, 30, 40, 45))
        add = rng.choice((15, 20, 25, 30, 35, 40, 45, 50))
        right = _clock_p2(start + add)
        # The hour not carried (or an hour added when none is due); minutes taken away; ten minutes off
        # either way (the spare covers a 30-minute draw, where the first two coincide).
        h, m = divmod(start, 60)
        no_carry = f"{h}.{(m + add) % 60:02d} น." if m + add >= 60 else _clock_p2(start + add + 60)
        wrongs = [no_carry, _clock_p2(start - add), _clock_p2(start + add + 10), _clock_p2(start + add - 10)]
        task = rng.choice(("ทำการบ้าน", "อ่านหนังสือ", "เล่นฟุตบอล", "ช่วยแม่ทำกับข้าว"))
        return (f"ต้นกล้าเริ่ม{task}เวลา {_clock_p2(start)} ใช้เวลา {add} นาที ทำเสร็จเวลาใด",
                right, [w for w in dict.fromkeys(wrongs) if w != right])


@question_type("math.time_before_p2", display_name={"th": "เวลาก่อนหน้ากี่นาที"},
               level=LEVEL, topic="เวลา")
class TimeBeforeP2(ChoiceType):
    def compose(self, rng: Random):
        end = rng.randint(8, 17) * 60 + rng.choice((0, 10, 15, 20, 30, 45))
        back = rng.choice((10, 15, 20, 25, 30, 40, 45))
        right = _clock_p2(end - back)
        wrongs = [_clock_p2(end + back), _clock_p2(end - back - 60), _clock_p2(end - back + 10)]
        event = rng.choice(("รถโรงเรียนออก", "ภาพยนตร์เริ่ม", "ร้านค้าเปิด", "การแข่งขันเริ่ม"))
        return (f"{event}เวลา {_clock_p2(end)} ต้องไปถึงก่อน {back} นาที ต้องไปถึงเวลาใด",
                right, [w for w in dict.fromkeys(wrongs) if w != right])


@question_type("math.months_p2", display_name={"th": "เดือนในหนึ่งปี"},
               level=LEVEL, topic="เวลา")
class MonthsP2(ChoiceType):
    def compose(self, rng: Random):
        i = rng.randrange(12)
        kind = rng.randrange(3)
        if kind == 0:
            right = _MONTHS[(i + 1) % 12]
            stem = f"เดือนที่อยู่ถัดจากเดือน{_MONTHS[i]}คือเดือนใด"
            wrongs = [_MONTHS[(i - 1) % 12], _MONTHS[(i + 2) % 12], _MONTHS[i]]
        elif kind == 1:
            right = _MONTHS[(i - 1) % 12]
            stem = f"เดือนที่อยู่ก่อนเดือน{_MONTHS[i]}คือเดือนใด"
            wrongs = [_MONTHS[(i + 1) % 12], _MONTHS[(i - 2) % 12], _MONTHS[i]]
        else:
            days = _MONTH_DAYS[i]
            right = _MONTHS[i]
            others = [m for m, d in zip(_MONTHS, _MONTH_DAYS) if d != days]
            stem = ("เดือนใดมี 28 หรือ 29 วัน" if days == 28 else f"เดือนใดมี {days} วัน")
            wrongs = rng.sample(others, 3)
        return stem, right, wrongs


@question_type("math.weeks_days_p2", display_name={"th": "สัปดาห์และวัน"},
               level=LEVEL, topic="เวลา")
class WeeksDaysP2(WordProblem):
    def expr(self, rng: Random):
        w = rng.randint(1, 8)
        d = rng.randint(0, 6)
        right = 7 * w + d
        prompt = f"{w} สัปดาห์{f' {d} วัน' if d else ''} เท่ากับกี่วัน"
        # A week taken as 5 school days; as 10 days; the numbers added.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(5 * w + d, 10 * w + d, w + d, right + 7, answer=right, lo=1))


@question_type("math.sum_durations_p2", display_name={"th": "รวมระยะเวลาเป็นชั่วโมงและนาที"},
               level=LEVEL, topic="เวลา")
class SumDurationsP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4157-2-2564-1-3.pdf, ตอนที่ 1 ข้อ 19",))

    def compose(self, rng: Random):
        first, second = rng.randint(25, 59), rng.randint(25, 59)
        total = first + second
        h, m = divmod(total, 60)
        right = f"{h} ชั่วโมง {m} นาที"
        return (f"อ่านหนังสือ {first} นาที แล้วทำการบ้าน {second} นาที "
                "ใช้เวลารวมกี่ชั่วโมง กี่นาที",
                right,
                # Carry at 100 instead of 60; subtract instead; lose the remainder;
                # carry an extra hour; add an extra ten minutes.
                list(dict.fromkeys([f"{total // 100} ชั่วโมง {total % 100} นาที",
                                    f"0 ชั่วโมง {abs(first - second)} นาที",
                                    f"{h} ชั่วโมง 0 นาที", f"{h + 1} ชั่วโมง {m} นาที",
                                    f"{(total + 10) // 60} ชั่วโมง {(total + 10) % 60} นาที"])))


@question_type("math.days_to_weeks_p2", display_name={"th": "เปลี่ยนจำนวนวันเป็นสัปดาห์"},
               level=LEVEL, topic="เวลา")
class DaysToWeeksP2(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4163-2-2565-2-3.pdf, ตอนที่ 1 ข้อ 1",))

    def expr(self, rng: Random):
        days = 7 * rng.randint(1, 12)
        weeks = days // 7
        return MathDraw("", str(weeks), prompt=f"{days} วัน คิดเป็นกี่สัปดาห์",
                        # Five days per week; multiply instead of divide; use the conversion factor.
                        distractors=_story.keep(days // 5, days * 7, 7, days, weeks + 1, answer=weeks, lo=1),
                        hint=rf"{days} \div 7 = {weeks}")


@question_type("math.colloquial_clock_p2", display_name={"th": "อ่านเวลาเป็นภาษาพูดตามช่วงวัน"},
               level=LEVEL, topic="เวลา")
class ColloquialClockP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4158-2-2564-1-2.pdf, ข้อ 2, 6, 8",))

    @staticmethod
    def spoken(h, m):
        if h <= 5:
            prefix = f"ตี{h}"
        elif h <= 11:
            prefix = f"{h} โมง"
        elif h <= 17:
            prefix = f"บ่าย {h - 12} โมง"
        else:
            prefix = f"{h - 18} ทุ่ม"
        return prefix + (f" {m} นาที" if m else "ตรง")

    def compose(self, rng: Random):
        hours = (*range(1, 6), *range(7, 12), *range(19, 24))
        h, m = rng.choice(hours), rng.choice(range(0, 60, 5))
        right = self.spoken(h, m)
        # Confuse the time period, the hour, or the minute-hand mark.
        opposite = h + 12 if h < 12 else h - 12
        wrongs = [self.spoken(opposite, m), self.spoken(h, (m + 5) % 60),
                  self.spoken(h, m // 5 if m else 30)]
        return f"เวลา {h:02d}.{m:02d} น. อ่านเป็นภาษาพูดได้อย่างไร", right, wrongs


@question_type("math.clock_hands_from_hour_p2", display_name={"th": "ตำแหน่งเข็มนาฬิกาเมื่อบอกชั่วโมงตรง"},
               level=LEVEL, topic="เวลา")
class ClockHandsFromHourP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4158-2-2564-1-2.pdf, ข้อ 3–5",))

    def compose(self, rng: Random):
        h = rng.randrange(24)
        mark = h % 12 or 12
        def label(a, b):
            return f"เข็มสั้นชี้เลข {a} เข็มยาวชี้เลข {b}"
        right = label(mark, 12)
        wrongs = [label(mark % 12 + 1, 12), label(mark, 3), label(mark, 6)]
        return f"เวลา {h:02d}.00 น. เข็มสั้นและเข็มยาวชี้เลขใด", right, wrongs


@question_type("math.clock_period_to_24h_p2", display_name={"th": "ใช้ช่วงวันแปลงหน้าปัดเป็นเวลา 24 ชั่วโมง"},
               level=LEVEL, topic="เวลา")
class ClockPeriodTo24hP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4158-2-2564-1-2.pdf, ข้อ 1, 7",))

    def compose(self, rng: Random):
        h, m, after = rng.randint(1, 11), rng.choice(range(0, 60, 5)), rng.choice((False, True))
        hour = h + 12 * after
        when = "หลังเที่ยงวันและก่อนเที่ยงคืน" if after else "หลังเที่ยงคืนและก่อนเที่ยงวัน"
        hand = f"อยู่ระหว่างเลข {h} กับ {h + 1}" if m else f"ชี้เลข {h}"
        right = f"{hour:02d}.{m:02d} น."
        wrongs = [f"{(hour + 12) % 24:02d}.{m:02d} น.", f"{(hour + 1) % 24:02d}.{m:02d} น.",
                  f"{hour:02d}.{m // 5 if m else 30:02d} น."]
        return (f"นาฬิกาเข็มสั้น{hand} เข็มยาวชี้เลข {m // 5 or 12} "
                f"ขณะนี้อยู่ในช่วง{when} เขียนเวลาแบบ 24 ชั่วโมงได้อย่างไร", right, wrongs)


@question_type("math.calendar_event_month_p2", display_name={"th": "อ่านเดือนของกิจกรรมจากปฏิทินนัดหมาย"},
               level=LEVEL, topic="เวลา")
class CalendarEventMonthP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4158-2-2564-1-2.pdf, ข้อ 9, 11",))
    MONTHS = ("มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
              "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม")

    def compose(self, rng: Random):
        events = [("สงกรานต์", 13, 4), ("สิ้นปี", 31, 12),
                  ("กีฬาสี", rng.randint(1, 28), rng.randint(1, 12)),
                  ("ทัศนศึกษา", rng.randint(1, 28), rng.randint(1, 12))]
        target, _, month = rng.choice(events)
        data = " · ".join(f"{name} {day}/{m}" for name, day, m in events)
        right = self.MONTHS[month - 1]
        return (f"ปฏิทินกิจกรรม (วัน/เดือน): {data} กิจกรรม{target}อยู่ในเดือนใด",
                right, rng.sample([x for x in self.MONTHS if x != right], 3))


@question_type("math.daily_schedule_activity_p2", display_name={"th": "อ่านกิจกรรมจากตารางเวลาประจำวัน"},
               level=LEVEL, topic="เวลา")
class DailyScheduleActivityP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4158-2-2564-1-2.pdf, ข้อ 10",))

    def compose(self, rng: Random):
        activities = ("รับประทานอาหารเช้า", "เคารพธงชาติ", "รับประทานอาหารกลางวัน", "เข้านอน")
        times = (rng.choice((6, 7)), 8, 12, rng.choice((20, 21)))
        target = rng.randrange(4)
        data = " · ".join(f"{h:02d}.00 น. {activity}" for h, activity in zip(times, activities))
        return (f"ตารางเวลาวันนี้: {data} ตามตาราง เวลา {times[target]:02d}.00 น. มีกิจกรรมใด",
                activities[target], [x for i, x in enumerate(activities) if i != target])


@question_type("math.month_ordinal_p2", display_name={"th": "เชื่อมชื่อเดือนกับลำดับเดือนในปี"}, level=LEVEL, topic="เวลา")
class MonthOrdinalP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-2/4170-2-2565-1-2.pdf, ข้อ 12–13',))

    def compose(self, rng: Random):
        i = rng.randrange(12)
        others = rng.sample([j for j in range(12) if j != i], 3)
        if rng.choice((False, True)):
            return f"เดือน{_MONTHS[i]}เป็นเดือนที่เท่าใดของปี", str(i + 1), [str(j + 1) for j in others]
        return f"เดือนที่ {i + 1} ของปีมีชื่อว่าเดือนใด", _MONTHS[i], [_MONTHS[j] for j in others]


@question_type("math.month_pair_days_p2", display_name={"th": "รวมจำนวนวันของสองเดือนตามลำดับเดือน"}, level=LEVEL, topic="เวลา")
class MonthPairDaysP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-2/4170-2-2565-1-2.pdf, ข้อ 14',))

    def compose(self, rng: Random):
        year = rng.choice((2023, 2024, 2025, 2028))
        a, b = sorted(rng.sample(range(1, 13), 2))
        def days(m):
            return 29 if m == 2 and year % 4 == 0 else _MONTH_DAYS[m - 1]
        x, y = days(a), days(b)
        total = x + y
        wrongs = [x, y, 60, 61, total - 1, total + 1, abs(x - y)]
        return (f"ในปี ค.ศ. {year} เดือนลำดับที่ {a} และ {b} รวมมีกี่วัน", str(total),
                [str(n) for n in dict.fromkeys(wrongs) if n != total])

# ── Salesian ป.2 word-problem papers 4166 (2/2565) and 4169 (1/2565), 2026-12 ──
from otk.core import content as _content  # noqa: E402
from otk.kit import math_problems as _mp  # noqa: E402


class _Hinted(_mp.ChoiceType):
    HINT = ""

    def build(self, rng, **params):
        question = super().build(rng, **params)
        question.hint = [_content.text(self.HINT)]
        return question


@question_type("math.elapsed_hours_minutes_p2", display_name={"th": "หาระยะเวลาระหว่างสองเวลาเป็นชั่วโมงและนาที"}, level={"th": "ป.2"}, topic="เวลา")
class ElapsedHoursMinutesP2(_Hinted):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-2/4169-2-2565-1-3.pdf, ข้อ 19",))
    HINT = "นับชั่วโมงเต็มจากเวลาเริ่มก่อน แล้วนับนาทีที่เหลือจนถึงเวลาเลิก"

    def compose(self, rng):
        clock = lambda t: f"{t // 60} นาฬิกา {t % 60} นาที"
        label = lambda h, m: f"{h} ชั่วโมง {m} นาที" if h else f"{m} นาที"
        while True:
            start = rng.randint(7 * 60, 16 * 60) // 5 * 5
            end = start + rng.randint(30, 200) // 5 * 5
            if end >= 21 * 60 or not start % 60 or not end % 60:
                continue
            hours, minutes = divmod(end - start, 60)
            sh, sm, eh, em = start // 60, start % 60, end // 60, end % 60
            # Hours and minutes subtracted separately with no borrow (|em − sm|);
            # an hour too many; the minutes of both times added.
            wrongs = [label(eh - sh, abs(em - sm)), label(hours + 1, minutes), label(eh - sh, (em + sm) % 60)]
            if len({label(hours, minutes), *wrongs}) == 4:
                break
        name = rng.choice(("สุภา", "ต้นกล้า", "มะลิ"))
        return (f"{name}เริ่มอ่านหนังสือเวลา {clock(start)} จนถึงเวลา {clock(end)} "
                f"{name}อ่านหนังสือนานเท่าไร", label(hours, minutes), wrongs)
