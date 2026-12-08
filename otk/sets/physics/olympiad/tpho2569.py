"""Reviewed TPhO 25 (2569) theory variants: finite-time heat-engine power."""

from decimal import Decimal, ROUND_HALF_UP
from math import log, log10, sqrt

from otk.core.mistakes import named
from otk.core.registry import question_type
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sheets.tpho2569_physics import q01, q02, q03, q04, q05, q06, q07, q08

R = 8.314
ENGINE_TOPIC = "กำลังของเครื่องยนต์ความร้อนในเวลาจำกัด"
ENGINE_SOLVERS = (q01, q02, q03, q04, q05, q06, q07, q08)
FRACTIONS = {5 / 3: "5/3", 7 / 5: "7/5", 4 / 3: "4/3", 9 / 7: "9/7", 1.5: "3/2"}


def number(value):
    """Three significant figures with stable half-up ties."""
    decimal_value = Decimal(f"{value:.12g}")
    exponent = decimal_value.adjusted()
    rounded = decimal_value.quantize(Decimal(1).scaleb(exponent - 2), rounding=ROUND_HALF_UP)
    exponent = rounded.adjusted()
    if -2 <= exponent <= 3:
        return f"{rounded:.{max(0, 2 - exponent)}f}"
    mantissa = rounded.scaleb(-exponent)
    return rf"{mantissa:.2f}\times10^{{{exponent}}}"


def fraction(value):
    return FRACTIONS.get(value, f"{value:g}")


CARNOT = (
    "วัฏจักรคาร์โนต์ของแก๊สอุดมคติ 1 mol: a→b ไอโซเทอร์มอลที่ T_H, b→c แอเดียแบติก, "
    "c→d ไอโซเทอร์มอลที่ T_C, d→a แอเดียแบติก ใช้ R=8.314 J/(mol·K) "
)


def engine_variant(n, rng):
    while True:
        t_hot = rng.choice((400.0, 500.0, 600.0, 800.0, 1000.0))
        t_cold = rng.choice((250.0, 300.0, 350.0))
        alpha = rng.choice((2.0, 3.0, 4.0, 5.0, 8.0, 10.0))
        if n == 1:
            heat_in = rng.choice((500.0, 800.0, 1000.0, 1200.0, 2000.0, 2400.0))
            hot_c = rng.choice((127.0, 227.0, 327.0, 427.0, 527.0))
            cold_c = rng.choice((-73.0, 27.0, 77.0))
            params = dict(heat_in=heat_in, hot_c=hot_c, cold_c=cold_c)
            hot, cold = hot_c + 273, cold_c + 273
            prompt = (
                f"เครื่องยนต์ผันกลับได้ทำงานระหว่างแหล่งความร้อน {hot_c:g} °C และ {cold_c:g} °C "
                f"สารทำงานรับความร้อน Q_H={heat_in:g} J ต่อรอบ และเอนโทรปีรวมของสารทำงานใน 1 รอบไม่เปลี่ยน "
                "จงหางานที่ได้ต่อรอบ (J) (T(K)=T(°C)+273)"
            )
            hint = r"\frac{Q_H}{T_H}=\frac{Q_C}{T_C}\Rightarrow W=Q_H\left(1-\frac{T_C}{T_H}\right)"
            slips = (heat_in * cold / hot, heat_in * (1 - cold_c / hot_c), heat_in * (hot / cold - 1))
        elif n == 2:
            params = dict(t_hot=t_hot, alpha=alpha)
            prompt = CARNOT + (
                f"เมื่อ T_H={t_hot:g} K และ V_b/V_a={alpha:g} จงหาความร้อน Q_H ที่แก๊สได้รับในช่วง a→b (J)"
            )
            hint = r"\Delta U=0\Rightarrow Q_H=\int_{V_a}^{V_b}p\,dV=RT_H\ln\frac{V_b}{V_a}"
            value = R * t_hot * log(alpha)
            slips = (R * t_hot * log10(alpha), R * t_hot * (alpha - 1), value + 1.5 * R * t_hot)
        elif n == 3:
            if t_cold >= t_hot:
                continue
            params = dict(t_hot=t_hot, t_cold=t_cold, alpha=alpha)
            prompt = CARNOT + (
                f"เมื่อ T_H={t_hot:g} K, T_C={t_cold:g} K และ V_b/V_a={alpha:g} จงหางาน W ที่แก๊สทำใน 1 รอบ (J)"
            )
            hint = r"W=\eta Q_H=\left(1-\frac{T_C}{T_H}\right)RT_H\ln\frac{V_b}{V_a}"
            slips = (
                R * t_hot * log(alpha),
                R * t_cold * log(alpha),
                R * (t_hot - t_cold) * log10(alpha),
            )
        elif n == 4:
            v_a = rng.choice((50.0, 80.0, 100.0, 200.0))
            v_b = v_a * rng.choice((2.0, 3.0, 4.0))
            v_c = v_b * rng.choice((2.0, 3.0, 4.0, 5.0))
            area = rng.choice((5.0, 10.0, 20.0))
            speed = rng.choice((10.0, 20.0, 25.0, 40.0))
            params = dict(v_a=v_a, v_b=v_b, v_c=v_c, area=area, speed=speed)
            prompt = CARNOT + (
                f"ปริมาตรกำหนดโดยตำแหน่งลูกสูบพื้นที่หน้าตัด A={area:g} cm² ซึ่งเคลื่อนที่ด้วยอัตราเร็วเฉลี่ย "
                f"v̄={speed:g} cm/s ในทุกกระบวนการ ถ้า V_a={v_a:g} cm³, V_b={v_b:g} cm³ และ V_c={v_c:g} cm³ "
                "จงหาเวลาที่ลูกสูบใช้ใน 1 รอบ (s)"
            )
            hint = r"s=2(x_c-x_a)=\frac{2(V_c-V_a)}{A},\quad\tau=\frac{s}{\bar v}"
            base = (v_c - v_a) / (area * speed)
            slips = (base, 2 * (v_b - v_a) / (area * speed), 4 * base)
        elif n == 5:
            p_kpa = rng.choice((100.0, 200.0, 300.0, 500.0))
            area_cm2 = rng.choice((20.0, 40.0, 50.0, 80.0))
            speed = rng.choice((0.5, 1.0, 2.0, 4.0))
            beta = rng.choice((1.5, 5 / 3, 2.0, 3.0))
            params = dict(p_kpa=p_kpa, area_cm2=area_cm2, speed=speed, alpha=alpha, beta=beta)
            prompt = CARNOT + (
                "แก๊สมี γ=5/3 ลูกสูบพื้นที่หน้าตัด A เคลื่อนที่ด้วยอัตราเร็วเฉลี่ย v̄ ในทุกกระบวนการ "
                "กำลัง P=W/τ โดย τ เป็นเวลา 1 รอบ "
                f"เมื่อ p_a={p_kpa:g} kPa, A={area_cm2:g} cm², v̄={speed:g} m/s, α=V_b/V_a={alpha:g} "
                f"และ β=T_H/T_C={fraction(beta)} จงหากำลัง P (W)"
            )
            hint = (
                r"V_c=\beta^{3/2}V_b,\ P=\frac{W}{\tau}=p_aA\bar v\cdot"
                r"\frac{(1-1/\beta)\ln\alpha}{2(\beta^{3/2}\alpha-1)}"
            )
            front = p_kpa * 1e3 * area_cm2 * 1e-4 * speed * (1 - 1 / beta) * log(alpha)
            value = front / (2 * (beta**1.5 * alpha - 1))
            slips = (2 * value, front / (2 * (beta**0.6 * alpha - 1)), front / (2 * (beta * alpha - 1)))
        elif n == 6:
            gamma = rng.choice((5 / 3, 7 / 5, 4 / 3, 9 / 7))
            params = dict(gamma=gamma)
            prompt = CARNOT + (
                f"แก๊สมีอัตราส่วนความจุความร้อน γ={fraction(gamma)} ลูกสูบเคลื่อนที่ด้วยอัตราเร็วเฉลี่ยคงตัว "
                "ทำให้เวลา 1 รอบคือ τ=2(V_c−V_a)/(Av̄) และกำลัง P=W/τ "
                "เมื่อ p_a คงที่และ α=V_b/V_a≫1 จงหาประสิทธิภาพ η*=1−T_C/T_H ที่ทำให้กำลังสูงสุด"
            )
            hint = (
                r"V_c=\beta^{1/(\gamma-1)}\alpha V_a,\ P\propto\frac{1-1/\beta}{\beta^{1/(\gamma-1)}}"
                r"\Rightarrow\beta^*=\gamma,\ \eta^*=1-\frac{1}{\gamma}"
            )
            slips = (1 / gamma, 1 - 1 / sqrt(gamma), gamma - 1)
        elif n == 7:
            k = rng.choice((2.0, 5.0, 10.0, 20.0))
            if t_cold >= t_hot:
                continue
            eta = 1 - t_cold / t_hot
            eta_cycle = rng.choice((0.1, 0.2, 0.25, 0.3))
            if eta_cycle >= eta:
                continue
            params = dict(k=k, t_hot=t_hot, t_cold=t_cold, eta_cycle=eta_cycle)
            prompt = (
                "แบบจำลองการนำความร้อน: สารทำงานทำวัฏจักรคาร์โนต์ผันกลับได้ภายในที่อุณหภูมิ T_H′ และ T_C′ "
                "รับความร้อน Q_H=k(T_H−T_H′)Δt และคายความร้อน Q_C=k(T_C′−T_C)Δt ช่วงละ Δt "
                "ช่วงแอเดียแบติกใช้เวลาน้อยมาก "
                f"เมื่อ k={k:g} W/K, T_H={t_hot:g} K, T_C={t_cold:g} K และประสิทธิภาพของวัฏจักร η′={eta_cycle:g} "
                "จงหากำลังเฉลี่ย P (W)"
            )
            hint = r"P=\frac{W}{2\Delta t}=kT_H\frac{\eta'(\eta-\eta')}{4(1-\eta')},\ \eta=1-\frac{T_C}{T_H}"
            value = k * t_hot * eta_cycle * (eta - eta_cycle) / (4 * (1 - eta_cycle))
            slips = (
                2 * value,
                k * t_hot * eta_cycle * (eta - eta_cycle) / 4,
                k * t_hot * eta * (eta - eta_cycle) / (4 * (1 - eta_cycle)),
            )
        else:
            if t_cold >= t_hot:
                continue
            params = dict(t_hot=t_hot, t_cold=t_cold)
            eta = 1 - t_cold / t_hot
            prompt = (
                "แบบจำลองการนำความร้อน: สารทำงานทำวัฏจักรผันกลับได้ภายใน รับและคายความร้อนผ่านสัมประสิทธิ์ "
                "การนำความร้อน k เดียวกันช่วงละ Δt จึงได้กำลัง P=kT_H·η′(η−η′)/(4(1−η′)) "
                f"สำหรับแหล่งความร้อน T_H={t_hot:g} K และ T_C={t_cold:g} K "
                "จงหาประสิทธิภาพ η′ ของวัฏจักรที่ทำให้กำลังสูงสุด"
            )
            hint = r"\frac{dg}{d\eta'}=0\Rightarrow\eta'^2-2\eta'+\eta=0,\ \eta'^*=1-\sqrt{1-\eta}=1-\sqrt{T_C/T_H}"
            slips = (eta, eta / 2, sqrt(1 - eta))
        answer = ENGINE_SOLVERS[n - 1].solve(**params)
        choices = [number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.engine2569_q{n:02}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


class EngineSheet(WordProblem):
    sheet_id = "tpho2569_physics"
    sheet = "ฟิสิกส์โอลิมปิกระดับชาติ ครั้งที่ 25 (2569)"


def engine_type(n, title):
    return question_type(
        f"phys.tpho2569_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=ENGINE_TOPIC,
    )


ENGINE_TITLES = {
    1: "งานของเครื่องยนต์ผันกลับได้จากสมดุลเอนโทรปี",
    2: "ความร้อนที่รับในช่วงไอโซเทอร์มอลร้อน",
    3: "งานต่อรอบของวัฏจักรคาร์โนต์",
    4: "เวลาต่อรอบของลูกสูบอัตราเร็วจำกัด",
    5: "กำลังของเครื่องยนต์ลูกสูบอัตราเร็วจำกัด",
    6: "ประสิทธิภาพที่กำลังสูงสุดของลูกสูบอัตราเร็วจำกัด",
    7: "กำลังของเครื่องยนต์แบบจำลองการนำความร้อน",
    8: "ประสิทธิภาพที่กำลังสูงสุดแบบเคอร์ซอน-อาห์ลบอร์น",
}


@engine_type(1, ENGINE_TITLES[1])
class EnginePart1(EngineSheet):
    def expr(self, rng):
        return engine_variant(1, rng)


@engine_type(2, ENGINE_TITLES[2])
class EnginePart2(EngineSheet):
    def expr(self, rng):
        return engine_variant(2, rng)


@engine_type(3, ENGINE_TITLES[3])
class EnginePart3(EngineSheet):
    def expr(self, rng):
        return engine_variant(3, rng)


@engine_type(4, ENGINE_TITLES[4])
class EnginePart4(EngineSheet):
    def expr(self, rng):
        return engine_variant(4, rng)


@engine_type(5, ENGINE_TITLES[5])
class EnginePart5(EngineSheet):
    def expr(self, rng):
        return engine_variant(5, rng)


@engine_type(6, ENGINE_TITLES[6])
class EnginePart6(EngineSheet):
    def expr(self, rng):
        return engine_variant(6, rng)


@engine_type(7, ENGINE_TITLES[7])
class EnginePart7(EngineSheet):
    def expr(self, rng):
        return engine_variant(7, rng)


@engine_type(8, ENGINE_TITLES[8])
class EnginePart8(EngineSheet):
    def expr(self, rng):
        return engine_variant(8, rng)
