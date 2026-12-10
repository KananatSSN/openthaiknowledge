"""Reviewed TPhO 25 (2569) theory and laboratory variants; laboratory draws use synthetic readings."""

from decimal import Decimal, ROUND_HALF_UP
from math import cos, exp, floor, log, log10, radians, sin, sqrt

from otk.core.content import text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sheets.tpho2569_physics import q01, q02, q03, q04, q05, q06, q07, q08
from otk.sheets.tpho2569_physics import q09, q10, q11, q12, q13, q14, q15, q16, q17
from otk.sheets.tpho2569_physics import q18, q19, q20, q21, q22, q23, q24, q25, q26, q27
from otk.sheets.tpho2569_physics import q28, q29, q30, q31, q32, q33, q34, q35, q36, q37
from otk.sheets.tpho2569_physics._graphene import PROFILES
from otk.sheets.tpho2569_physics._lab import fit as line_fit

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


GRAPHENE_TOPIC = "การไหลของอิเล็กตรอนในแกรฟีน"
GRAPHENE_SOLVERS = {9: q09, 11: q11, 12: q12, 14: q14, 15: q15, 16: q16, 17: q17}
SUPERSCRIPT = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
GRAPHENE_CONSTANTS = "(e=1.602×10⁻¹⁹ C, mₑ=9.109×10⁻³¹ kg, มวลยังผล m=0.01mₑ) "


def sci(value):
    """1.0e12 -> 1.0×10¹²; plain for 0.01 <= |value| < 1e4."""
    if 0.01 <= abs(value) < 1e4:
        return f"{value:g}"
    exponent = floor(log10(abs(value)))
    mantissa = value / 10**exponent
    return f"{mantissa:.1f}×10" + str(exponent).translate(SUPERSCRIPT)


def sheet_text(n_cm2, extra=""):
    return (
        "แผ่นแกรฟีนยาวมากกว้าง w ขอบอยู่ที่ y=±w/2 สนามไฟฟ้า E คงตัวตามแกน x "
        f"ความหนาแน่นอิเล็กตรอน n={sci(n_cm2)} cm⁻² " + GRAPHENE_CONSTANTS + extra
    )


OHMIC = "การไหลแบบโอห์ม: −neE=Π_x/τ และความหนาแน่นกระแสต่อความกว้าง j_x=−(e/m)Π_x "
HYDRO = "การไหลแบบไฮโดรไดนามิกส์: neE=ν∂²Π_x/∂y² โดยไม่มีกระแสที่ขอบ j(y=±w/2)=0 และ j_x=−(e/m)Π_x "


def graphene_variant(n, rng):
    while True:
        n_cm2 = rng.choice((5.0e11, 1.0e12, 2.0e12, 3.0e12))
        field = rng.choice((100.0, 500.0, 1000.0, 2000.0))
        tau_ps = rng.choice((0.2, 0.5, 1.0, 2.0))
        width_um = rng.choice((0.5, 1.0, 2.0, 5.0))
        nu = rng.choice((0.1, 0.2, 0.3, 0.5))
        if n == 9:
            params = dict(n_cm2=n_cm2, field=field, tau_ps=tau_ps)
            prompt = sheet_text(n_cm2, OHMIC) + (
                f"เมื่อ E={field:g} V/m และ τ={tau_ps:g} ps จงหาขนาดความหนาแน่นกระแส j_x (A/m)"
            )
            hint = r"\Pi_x=-neE\tau\Rightarrow j_x=\frac{ne^2E\tau}{m}"
            value = q09.solve(**params)
            slips = (value / 100, value / 1e4, value / 1.602e-19)
        elif n == 11:
            params = dict(n_cm2=n_cm2, field=field, tau_ps=tau_ps, width_um=width_um)
            prompt = sheet_text(n_cm2, OHMIC) + (
                f"เมื่อ E={field:g} V/m, τ={tau_ps:g} ps และ w={width_um:g} μm "
                "จงหากระแสไฟฟ้าทั้งหมดที่ไหลผ่านแผ่น (μA)"
            )
            hint = r"I=\int_{-w/2}^{w/2}j_x\,dy=\frac{ne^2E\tau w}{m}"
            value = q11.solve(**params)
            slips = (value / 2, value / (tau_ps * 1e-12) ** 2, value / 1.602e-19)
        elif n == 12:
            frac = rng.choice((0.0, 0.1, 0.2, 0.25, -0.2, -0.3))
            y_um = frac * width_um
            params = dict(n_cm2=n_cm2, field=field, nu=nu, width_um=width_um, y_um=y_um)
            prompt = sheet_text(n_cm2, HYDRO) + (
                f"เมื่อ E={field:g} V/m, ν={nu:g} m²/s และ w={width_um:g} μm "
                f"จงหาขนาดความหนาแน่นกระแส j_x ที่ y={y_um:g} μm (A/m)"
            )
            hint = r"j_x=\frac{ne^2E}{2\nu m}\left(\frac{w^2}{4}-y^2\right)"
            w, y = width_um * 1e-6, y_um * 1e-6
            front = n_cm2 * 1e4 * 1.602e-19**2 * field / (2 * nu * 0.01 * 9.109e-31)
            value = front * (w * w / 4 - y * y)
            slips = (2 * value, front * (w * w - y * y), front * (w * w / 4 + y * y))
        elif n == 14:
            params = dict(n_cm2=n_cm2, field=field, nu=nu, width_um=width_um)
            prompt = sheet_text(n_cm2, HYDRO) + (
                f"เมื่อ E={field:g} V/m, ν={nu:g} m²/s และ w={width_um:g} μm "
                "จงหากระแสไฟฟ้าทั้งหมดต่อความกว้าง I/w (A/m)"
            )
            hint = r"\frac{I}{w}=\frac{1}{w}\int_{-w/2}^{w/2}j_x\,dy=\frac{ne^2Ew^2}{12\nu m}"
            value = q14.solve(**params)
            slips = (value * 12 / 8, value / 2, value * width_um * 1e-6)
        elif n == 15:
            sigma = rng.choice((0.8, 1.2, 1.9, 2.5, 3.0))
            width2 = rng.choice((0.2, 0.25, 0.4, 0.5))
            params = dict(n_cm2=n_cm2, sigma_kohm=sigma, width2_um2=width2)
            prompt = sheet_text(n_cm2, HYDRO) + (
                "วัดสภาพนำไฟฟ้า σ=(I/w)/E ของแผ่นกว้างต่าง ๆ ได้กราฟ σ กับ w² เป็นเส้นตรงผ่านจุดกำเนิด "
                f"ผ่านจุด w²={width2:g} μm², σ={sigma:g} (kΩ)⁻¹ จงหาสัมประสิทธิ์ความหนืด ν (m²/s)"
            )
            hint = r"\sigma=\frac{ne^2}{12\nu m}w^2\Rightarrow\nu=\frac{ne^2}{12m\,s},\ (\mathrm{k\Omega})^{-1}=10^{-3}\,\Omega^{-1}"
            value = q15.solve(**params)
            slips = (value * 1e-6, value / 100, value * 12 / 8)
        elif n in (16, 17):
            heat_field = rng.choice((5.0e3, 1.0e4, 2.0e4))
            eta = rng.choice((1.0e-7, 1.0e-6, 2.0e-6, 5.0e-6))
            heating = (
                "อุณหภูมิที่ขอบคงที่ T(±w/2)=T₀ และการกระจายอุณหภูมิเป็นไปตาม −η d²T/dy²=j·E "
                f"เมื่อ E={sci(heat_field)} V/m, w={width_um:g} μm, η={sci(eta)} W/K "
            )
            if n == 16:
                params = dict(n_cm2=n_cm2, field=heat_field, tau_ps=tau_ps, width_um=width_um, eta=eta)
                prompt = sheet_text(n_cm2, OHMIC) + heating + (
                    f"และ τ={tau_ps:g} ps จงหาอุณหภูมิที่เพิ่มขึ้นเฉลี่ย ΔT̄=(1/w)∫(T−T₀)dy (K)"
                )
                hint = r"T-T_0=\frac{ne^2E^2\tau}{2\eta m}\left(\frac{w^2}{4}-y^2\right),\ \overline{\Delta T}=\frac{ne^2E^2\tau w^2}{12\eta m}"
                value = q16.solve(**params)
                slips = (value * 12 / 8, value / heat_field, value / 100)
            else:
                params = dict(n_cm2=n_cm2, field=heat_field, nu=nu, width_um=width_um, eta=eta)
                prompt = sheet_text(n_cm2, HYDRO) + heating + (
                    f"และ ν={nu:g} m²/s จงหาอุณหภูมิที่เพิ่มขึ้นเฉลี่ย ΔT̄=(1/w)∫(T−T₀)dy (K)"
                )
                hint = r"\overline{\Delta T}=\frac{ne^2E^2w^4}{120\nu\eta m}"
                value = q17.solve(**params)
                slips = (value * 120 * 5 / 384, value * 120 / 96, value / 100)
        answer = GRAPHENE_SOLVERS[n].solve(**params)
        choices = [number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.graphene2569_q{n:02}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


PROFILE_TEXT = {
    "uniform_against_field": "สม่ำเสมอทั่วความกว้าง และมีทิศตรงข้ามกับสนามไฟฟ้า",
    "uniform_along_field": "สม่ำเสมอทั่วความกว้าง และมีทิศเดียวกับสนามไฟฟ้า",
    "parabolic_against_field": "เป็นพาราโบลา มากสุดกลางแผ่นและเป็นศูนย์ที่ขอบ มีทิศตรงข้ามกับสนามไฟฟ้า",
    "parabolic_along_field": "เป็นพาราโบลา มากสุดกลางแผ่นและเป็นศูนย์ที่ขอบ มีทิศเดียวกับสนามไฟฟ้า",
    "edge_peaked_against_field": "เป็นพาราโบลา มากสุดที่ขอบและเป็นศูนย์กลางแผ่น มีทิศตรงข้ามกับสนามไฟฟ้า",
}
PROFILE_SLIPS = {
    10: {"uniform_along_field": "forgets_negative_charge", "parabolic_against_field": "uses_viscous_profile",
         "parabolic_along_field": "viscous_profile_and_sign"},
    13: {"parabolic_along_field": "forgets_negative_charge", "edge_peaked_against_field": "puts_peak_at_edges",
         "uniform_along_field": "ignores_edge_and_sign"},
}


def profile_question(n, rng):
    solver = q10 if n == 10 else q13
    params = rng.choice((solver.PARAMS, *solver.VARIANTS))
    correct = PROFILES[solver.solve(**params)]
    model = OHMIC if n == 10 else HYDRO
    direction = "+x" if params["field"] > 0 else "−x"
    stem = sheet_text(1.0e12, model) + (
        f"ถ้าสนามไฟฟ้าชี้ไปทาง {direction} ข้อใดอธิบายความหนาแน่นโมเมนตัม Π_x(y) ของอิเล็กตรอนได้ถูกต้อง"
    )
    hint = (
        "Π_x=−neEτ ไม่ขึ้นกับ y และประจุอิเล็กตรอนเป็นลบ" if n == 10
        else "∂²Π_x/∂y² คงตัว จึงเป็นพาราโบลาที่เป็นศูนย์ที่ขอบ และ Π_x มีทิศตรงข้ามกับ E"
    )
    return GeneratedQuestion(
        stem=[text(stem)],
        correct=[text(PROFILE_TEXT[correct])],
        distractors=fixed(*(
            [text(named(f"phys.graphene2569_q{n:02}_{slip}", PROFILE_TEXT[shape]))]
            for shape, slip in PROFILE_SLIPS[n].items()
        )),
        topic=GRAPHENE_TOPIC,
        hint=[text(hint)],
    )


class GrapheneProfile(QuestionType):
    sheet_id = "tpho2569_physics"
    sheet = "ฟิสิกส์โอลิมปิกระดับชาติ ครั้งที่ 25 (2569)"


def graphene_type(n, title):
    return question_type(
        f"phys.tpho2569_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=GRAPHENE_TOPIC,
    )


GRAPHENE_TITLES = {
    9: "ความหนาแน่นกระแสแบบโอห์มในแกรฟีน",
    10: "รูปแบบความหนาแน่นโมเมนตัมแบบโอห์ม",
    11: "กระแสรวมแบบโอห์มในแผ่นแกรฟีน",
    12: "ความหนาแน่นกระแสแบบไฮโดรไดนามิกส์",
    13: "รูปแบบความหนาแน่นโมเมนตัมแบบไฮโดรไดนามิกส์",
    14: "กระแสต่อความกว้างแบบไฮโดรไดนามิกส์",
    15: "ความหนืดของอิเล็กตรอนจากกราฟสภาพนำไฟฟ้า",
    16: "อุณหภูมิเพิ่มเฉลี่ยจากการไหลแบบโอห์ม",
    17: "อุณหภูมิเพิ่มเฉลี่ยจากการไหลแบบไฮโดรไดนามิกส์",
}


@graphene_type(9, GRAPHENE_TITLES[9])
class GraphenePart9(EngineSheet):
    def expr(self, rng):
        return graphene_variant(9, rng)


@graphene_type(10, GRAPHENE_TITLES[10])
class GraphenePart10(GrapheneProfile):
    def build(self, rng, **params):
        return profile_question(10, rng)


@graphene_type(11, GRAPHENE_TITLES[11])
class GraphenePart11(EngineSheet):
    def expr(self, rng):
        return graphene_variant(11, rng)


@graphene_type(12, GRAPHENE_TITLES[12])
class GraphenePart12(EngineSheet):
    def expr(self, rng):
        return graphene_variant(12, rng)


@graphene_type(13, GRAPHENE_TITLES[13])
class GraphenePart13(GrapheneProfile):
    def build(self, rng, **params):
        return profile_question(13, rng)


@graphene_type(14, GRAPHENE_TITLES[14])
class GraphenePart14(EngineSheet):
    def expr(self, rng):
        return graphene_variant(14, rng)


@graphene_type(15, GRAPHENE_TITLES[15])
class GraphenePart15(EngineSheet):
    def expr(self, rng):
        return graphene_variant(15, rng)


@graphene_type(16, GRAPHENE_TITLES[16])
class GraphenePart16(EngineSheet):
    def expr(self, rng):
        return graphene_variant(16, rng)


@graphene_type(17, GRAPHENE_TITLES[17])
class GraphenePart17(EngineSheet):
    def expr(self, rng):
        return graphene_variant(17, rng)


BOOMERANG_TOPIC = "พลศาสตร์ของบูมเมอแรง"
BOOMERANG_SOLVERS = {18: q18, 20: q20, 21: q21, 22: q22, 23: q23, 25: q25, 26: q26, 27: q27}
BOOMERANG = (
    "บูมเมอแรง 4 ปกรูปกากบาท ทำจากแผ่นสี่เหลี่ยมบางสม่ำเสมอ 4 แผ่น มวลรวม M (ปกละ M/4) "
    "แต่ละปกยาว ℓ วัดจากจุดศูนย์กลางมวล O และกว้าง βℓ "
)
AERO = (
    "จุด O เคลื่อนที่ด้วยอัตราเร็ว v ตามแกน x และหมุนรอบ O ด้วย ω ในระนาบ xy "
    "แรงยกต่อพื้นที่ย่อยตั้งฉากกับระนาบ dF=½C_Lρv_t²dA โดย v_t เป็นองค์ประกอบความเร็วอากาศที่ตั้งฉากกับแกนปก "
    "และบนปกที่ทำมุม θ กับแกน y มี v_t=ωr+v cos θ (β≪1 ไม่มีแรงต้าน) "
)
ORBIT = (
    "บูมเมอแรงบินเป็นวงกลมระดับรัศมี R ด้วยอัตราเร็วเชิงมุมการโคจร Ω=v/R ระนาบของบูมเมอแรงเอียงทำมุม φ กับแนวดิ่ง "
    "ทอร์กลัพธ์ τ=(2/3)ρC_Lβℓ⁴ωv ทำให้โมเมนตัมเชิงมุม L=Iω หมุนควงด้วย Ω=τ/(L cos φ) "
)
DIMENSION_TARGETS = {"force": "แรงยก dF", "power": "กำลัง dP", "mass_flow": "อัตราการไหลของมวล dṁ"}
DIMENSION_SLIPS = ("swapped", "v_exponent_plus", "v_exponent_minus", "rho_exponent_plus")


def plates(mass_g, length_cm, beta):
    return f"เมื่อ M={mass_g:g} g, ℓ={length_cm:g} cm และ β={beta:g} "


def boomerang_variant(n, rng):
    while True:
        mass_g = rng.choice((60.0, 80.0, 100.0, 150.0))
        length_cm = rng.choice((10.0, 12.0, 15.0, 20.0))
        beta = rng.choice((0.15, 0.2, 0.25, 0.3))
        rho = rng.choice((1.1, 1.2, 1.3))
        c_lift = rng.choice((0.4, 0.5, 0.6))
        omega = rng.choice((40.0, 50.0, 60.0, 80.0))
        v = rng.choice((10.0, 15.0, 20.0, 25.0))
        phi = rng.choice((20.0, 30.0, 45.0, 60.0))
        air = f"ρ={rho:g} kg/m³, C_L={c_lift:g} "
        mass, length = mass_g / 1000, length_cm / 100
        variant = ""
        if n == 18:
            params = dict(mass_g=mass_g, length_cm=length_cm, beta=beta)
            prompt = BOOMERANG + plates(mass_g, length_cm, beta) + (
                "จงหาโมเมนต์ความเฉื่อยรอบแกนผ่าน O ตั้งฉากกับระนาบ (kg·m²) "
                "(แผ่นสี่เหลี่ยมมวล m กว้าง W ยาว L รอบแกนผ่านจุดศูนย์กลางมวล: m(W²+L²)/12)"
            )
            hint = r"I=4\left[\frac{M}{4}\frac{(\beta\ell)^2+\ell^2}{12}+\frac{M}{4}\left(\frac{\ell}{2}\right)^2\right]=\frac{M\ell^2(\beta^2+4)}{12}"
            value = q18.solve(**params)
            slips = (mass * length**2 * (beta**2 + 1) / 12, mass * length**2 * (beta**2 + 13) / 12, 4 * value)
        elif n == 19:
            target = rng.choice(tuple(DIMENSION_TARGETS))
            p, q = q19.solve(target)
            prompt = (
                f"แบบจำลองให้{DIMENSION_TARGETS[target]}บนพื้นที่ย่อย dA เป็น ½Cρ^p v^q dA "
                "เมื่อ ρ เป็นความหนาแน่นอากาศ v เป็นอัตราเร็ว และ C ไม่มีมิติ "
                "จงใช้การวิเคราะห์เชิงมิติหาเลขชี้กำลัง p และ q"
            )
            hint = r"[\rho]=ML^{-3},\ [v]=LT^{-1},\ [dA]=L^2"
            candidates = ((q, p), (p, q + 1), (p, q - 1), (p + 1, q))
            pairs, names = [], []
            for pair, name in zip(candidates, DIMENSION_SLIPS):
                if pair != (p, q) and pair not in pairs:
                    pairs.append(pair)
                    names.append(name)
            return MathDraw(
                "",
                rf"p={p},\ q={q}",
                prompt=prompt,
                hint=hint,
                distractors=[
                    named(f"phys.boomerang2569_q19_{name}", rf"p={a},\ q={b}")
                    for (a, b), name in list(zip(pairs, names))[:3]
                ],
                variant="dimensions",
            )
        elif n == 20:
            theta = rng.choice((0.0, 30.0, 45.0, 60.0))
            r = rng.choice((0.05, 0.1, 0.12, 0.15))
            params = dict(v=v, omega=omega, theta_deg=theta, r=r)
            prompt = (
                "จุดศูนย์กลางมวล O ของบูมเมอแรงเคลื่อนที่ด้วยอัตราเร็ว v ตามแกน x และหมุนรอบ O ด้วยอัตราเร็วเชิงมุม ω "
                "ในทิศที่ปลายปก 1 ด้านบนเคลื่อนไปทาง +x แกนของปก 1 ทำมุม θ กับแกน y "
                f"เมื่อ v={v:g} m/s, ω={omega:g} rad/s, θ={theta:g}° จงหาองค์ประกอบความเร็วอากาศที่ตั้งฉากกับแกนปก "
                f"v_t ที่ระยะ r={r:g} m จาก O บนปก 1 (m/s)"
            )
            hint = r"v_t=\omega r+v\cos\theta"
            value = q20.solve(**params)
            slips = (
                omega * r + v * sin(radians(theta)),
                abs(omega * r - v * cos(radians(theta))),
                sqrt((omega * r) ** 2 + v**2),
            )
        elif n == 21:
            length = rng.choice((0.1, 0.12, 0.15, 0.2))
            if v <= omega * length * 1.2:
                continue
            params = dict(v=v, omega=omega, length=length)
            prompt = AERO + (
                f"ขณะ θ=0° (ปก 1 ชี้ขึ้นตามแกน y) เมื่อ v={v:g} m/s, ω={omega:g} rad/s และ ℓ={length:g} m (v>ωℓ) "
                "v_t บนปกแนวดิ่งมากที่สุดที่ปลายปกบนและน้อยที่สุดที่ปลายปกล่าง "
                "จงหาอัตราส่วน v_t ที่ปลายปกบนต่อ v_t ที่ปลายปกล่าง"
            )
            hint = r"\frac{v+\omega\ell}{v-\omega\ell}"
            value = q21.solve(**params)
            slips = (
                (v - omega * length) / (v + omega * length),
                (v + omega * length) / v,
                (v + omega * length / 2) / (v - omega * length / 2),
            )
        elif n in (22, 23):
            params = dict(rho=rho, c_lift=c_lift, beta=beta, length=length, omega=omega, v=v)
            given = BOOMERANG + AERO + f"เมื่อ ℓ={length_cm:g} cm, β={beta:g}, ω={omega:g} rad/s, v={v:g} m/s, " + air
            if n == 22:
                prompt = given + "จงหาขนาดแรงยกลัพธ์ที่กระทำต่อบูมเมอแรง (N)"
                hint = r"F=\sum_k\int_0^\ell\tfrac12C_L\rho(\omega r+v\cos\theta_k)^2\beta\ell\,dr=\rho C_L\beta\ell^2\left(\tfrac23\omega^2\ell^2+v^2\right)"
                value = q22.solve(**params)
                k = rho * c_lift * beta * length**2
                slips = (
                    2 * value,
                    2 * k * (omega**2 * length**2 / 3 + omega * v * length + v**2),
                    k * (2 * omega**2 * length**2 + v**2),
                )
            else:
                prompt = given + "จงหาขนาดทอร์กลัพธ์รอบ O (N·m)"
                hint = r"\tau=\Big|\sum_k\int_0^\ell r\,dF_k\,\hat n_k\Big|=\tfrac23\rho C_L\beta\ell^4\omega v"
                value = q23.solve(**params)
                slips = (2 * value, value * 3 / 4, value * 3 / 2)
        elif n in (25, 26):
            setting = BOOMERANG + ORBIT + plates(mass_g, length_cm, beta) + air + f"φ={phi:g}° "
            if n == 25:
                params = dict(mass_g=mass_g, length_cm=length_cm, beta=beta, rho=rho, c_lift=c_lift, v=v, phi_deg=phi)
                prompt = setting + f"และ v={v:g} m/s จงหา Ω (rad/s)"
                hint = r"\Omega=\frac{\tau}{I\omega\cos\phi}=\frac{8\rho C_L\beta\ell^2v}{M(\beta^2+4)\cos\phi}"
                value = q25.solve(**params)
                slips = (
                    value * cos(radians(phi)),
                    value * cos(radians(phi)) / sin(radians(phi)),
                    value * (beta**2 + 4) / (beta**2 + 1),
                )
            else:
                params = dict(mass_g=mass_g, length_cm=length_cm, beta=beta, rho=rho, c_lift=c_lift, phi_deg=phi)
                prompt = setting + "จงหารัศมีวงโคจร R (m)"
                hint = r"R=\frac{v}{\Omega}=\frac{M(\beta^2+4)\cos\phi}{8\rho C_L\beta\ell^2}"
                value = q26.solve(**params)
                slips = (
                    value * sin(radians(phi)) / cos(radians(phi)),
                    value * (beta**2 + 1) / (beta**2 + 4),
                    value * 2,
                )
        else:
            v1 = rng.choice((15.0, 18.0, 20.0))
            v2 = v1 + rng.choice((4.0, 5.0, 8.0))
            params = dict(mass_g=mass_g, length_cm=length_cm, beta=beta, rho=rho, c_lift=c_lift, omega=omega, v1=v1, v2=v2)
            lift = rho * c_lift * beta * length**2 * (2 / 3 * omega**2 * length**2 + v1**2)
            if mass * 9.8 >= lift * 0.95:
                continue
            prompt = BOOMERANG + ORBIT + plates(mass_g, length_cm, beta) + air + (
                f"ω={omega:g} rad/s คงที่ แรงยกลัพธ์ F=ρC_Lβℓ²(⅔ω²ℓ²+v²) และสมดุลแนวดิ่ง F sin φ=Mg (g=9.8 m/s²) "
                f"ถ้าขว้างให้ v เพิ่มจาก {v1:g} m/s เป็น {v2:g} m/s รัศมีวงโคจรใหม่เป็นกี่เท่าของเดิม"
            )
            hint = r"R\propto\cos\phi,\ \sin\phi=\frac{Mg}{F(v)}\Rightarrow\frac{R_2}{R_1}=\frac{\cos\phi_2}{\cos\phi_1}"
            value = q27.solve(**params)
            slips = (v2 / v1, 1 / value, (v2 / v1) ** 2)
        answer = BOOMERANG_SOLVERS[n].solve(**params)
        choices = [number(x) for x in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.boomerang2569_q{n}_slip{i}", x) for i, x in enumerate(choices[1:], 1)
            ],
            variant=variant,
        )


DIRECTION_TEXT = {
    "L_normal_torque_along_v": "L ตั้งฉากกับระนาบบูมเมอแรง ส่วน τ อยู่ในระนาบบูมเมอแรงและขนานกับแนวความเร็ว v",
    "L_normal_torque_normal": "L ตั้งฉากกับระนาบบูมเมอแรง และ τ ก็ตั้งฉากกับระนาบในแนวเดียวกับ L",
    "L_normal_torque_across_v": "L ตั้งฉากกับระนาบบูมเมอแรง ส่วน τ อยู่ในระนาบและตั้งฉากกับแนวความเร็ว v",
    "L_in_plane_torque_along_v": "L อยู่ในระนาบบูมเมอแรง และ τ อยู่ในระนาบขนานกับแนวความเร็ว v",
}
DIRECTION_SLIPS = {
    "L_normal_torque_normal": "torque_along_spin",
    "L_normal_torque_across_v": "torque_across_velocity",
    "L_in_plane_torque_along_v": "spin_axis_in_plane",
}


def direction_question(rng):
    params = rng.choice((q24.PARAMS, *q24.VARIANTS))
    correct = q24.OPTIONS[q24.solve(**params)]
    stem = BOOMERANG + AERO + (
        f"เมื่อ ω={params['omega']:g} rad/s และ v={params['v']:g} m/s "
        "ข้อใดบอกแนวของโมเมนตัมเชิงมุม L และทอร์กลัพธ์ τ รอบ O ได้ถูกต้อง"
    )
    return GeneratedQuestion(
        stem=[text(stem)],
        correct=[text(DIRECTION_TEXT[correct])],
        distractors=fixed(*(
            [text(named(f"phys.boomerang2569_q24_{slip}", DIRECTION_TEXT[option]))]
            for option, slip in DIRECTION_SLIPS.items()
        )),
        topic=BOOMERANG_TOPIC,
        hint=[text("L=Iω ตามแกนหมุน; แรงยกตั้งฉากกับระนาบ แขนโมเมนต์อยู่ในระนาบ ปกบนและล่างมีแรงยกต่างกันจึงได้ τ ในระนาบตามแนว v")],
    )


def boomerang_type(n, title):
    return question_type(
        f"phys.tpho2569_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=BOOMERANG_TOPIC,
    )


BOOMERANG_TITLES = {
    18: "โมเมนต์ความเฉื่อยของบูมเมอแรง 4 ปก",
    19: "เลขชี้กำลังจากการวิเคราะห์เชิงมิติ",
    20: "ความเร็วอากาศตั้งฉากกับปกบูมเมอแรง",
    21: "อัตราส่วนความเร็วอากาศที่ปลายปกบนและล่าง",
    22: "แรงยกลัพธ์ของบูมเมอแรง",
    23: "ทอร์กลัพธ์ของบูมเมอแรง",
    24: "แนวของโมเมนตัมเชิงมุมและทอร์กของบูมเมอแรง",
    25: "อัตราเร็วเชิงมุมการโคจรของบูมเมอแรง",
    26: "รัศมีวงโคจรของบูมเมอแรง",
    27: "รัศมีวงโคจรเมื่อขว้างเร็วขึ้น",
}


@boomerang_type(18, BOOMERANG_TITLES[18])
class BoomerangPart18(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(18, rng)


@boomerang_type(19, BOOMERANG_TITLES[19])
class BoomerangPart19(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(19, rng)


@boomerang_type(20, BOOMERANG_TITLES[20])
class BoomerangPart20(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(20, rng)


@boomerang_type(21, BOOMERANG_TITLES[21])
class BoomerangPart21(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(21, rng)


@boomerang_type(22, BOOMERANG_TITLES[22])
class BoomerangPart22(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(22, rng)


@boomerang_type(23, BOOMERANG_TITLES[23])
class BoomerangPart23(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(23, rng)


@boomerang_type(24, BOOMERANG_TITLES[24])
class BoomerangPart24(GrapheneProfile):
    def build(self, rng, **params):
        return direction_question(rng)


@boomerang_type(25, BOOMERANG_TITLES[25])
class BoomerangPart25(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(25, rng)


@boomerang_type(26, BOOMERANG_TITLES[26])
class BoomerangPart26(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(26, rng)


@boomerang_type(27, BOOMERANG_TITLES[27])
class BoomerangPart27(EngineSheet):
    def expr(self, rng):
        return boomerang_variant(27, rng)


LAB_TOPIC = "สมบัติของอุปกรณ์กึ่งตัวนำ"
LAB_SOLVERS = {28: q28, 29: q29, 30: q30, 31: q31, 32: q32, 33: q33, 34: q34, 35: q35, 36: q36, 37: q37}
LAB_NOTE = "ข้อมูลสังเคราะห์จากการทดลองอุปกรณ์กึ่งตัวนำ "
METER = {"200 mV": (0.1, 0.7, 3, "0.1 mV"), "2000 mV": (1.0, 0.5, 2, "1 mV"), "20.00 V": (10.0, 0.7, 3, "0.01 V")}


def sig3(value):
    """Round a reading to three significant figures, as a meter shows it."""
    return float(f"{value:.3g}")


def listing(values):
    return ", ".join(f"{v:g}" for v in values)


def lab_variant(n, rng):
    while True:
        if n == 28:
            scale = rng.choice(tuple(METER))
            resolution, percent, digits, shown = METER[scale]
            if scale == "200 mV":
                reading = rng.randrange(200, 2000) / 10
                display = f"{reading:.1f} mV"
            elif scale == "2000 mV":
                reading = float(rng.randrange(200, 2000))
                display = f"{reading:.0f} mV"
            else:
                reading = rng.randrange(200, 2000) * 10.0
                display = f"{reading / 1000:.2f} V"
            params = dict(reading=reading, scale=scale)
            prompt = (
                f"มัลติมิเตอร์ตั้งช่วงวัด {scale} (ความละเอียด {shown}) มีความคลาดเคลื่อน ±({percent:g}% + {digits}) "
                f"หมายถึง {percent:g}% ของค่าที่อ่านได้บวก {digits} เท่าของความละเอียด ถ้าหน้าจอแสดง {display} "
                "จงหาค่าคลาดเคลื่อนของการวัด (mV)"
            )
            hint = r"\Delta V=\frac{a}{100}V_{\text{read}}+k\times\text{resolution}"
            value = q28.solve(**params)
            full = {"200 mV": 200.0, "2000 mV": 2000.0, "20.00 V": 20000.0}[scale]
            slips = (reading * percent / 100, reading * percent / 100 + digits, full * percent / 100 + digits * resolution)
        elif n == 29:
            v_ab = rng.choice((2.95, 3.10, 3.20, 3.28, 3.31))
            i = rng.randrange(1, 20)
            resistor = rng.choice((100.0, 150.0, 220.0))
            params = dict(v_ab=v_ab, i=i, resistor=resistor)
            prompt = (
                f"ตัวต้านทาน {resistor:g} Ω เท่ากัน 20 ตัว R₁…R₂₀ ต่ออนุกรมจากจุด A ถึงจุด B ต่อแบตเตอรี่ ΔV_AB={v_ab:g} V "
                f"จุด P อยู่ที่แพดถัดจาก R_{i} (R_x=R₁+…+R_{i}, R_y=R_{i + 1}+…+R₂₀) "
                f"จงหาความต่างศักย์ ΔV_PB (V)"
            )
            hint = r"\Delta V_{PB}=\frac{R_y}{R_x+R_y}\Delta V_{AB}=\frac{20-i}{20}\Delta V_{AB}"
            slips = (v_ab * i / 20, v_ab * (20 - i) / 19, v_ab * (21 - i) / 20)
        elif n == 30:
            ideal = rng.choice((1.0, 1.1, 1.3, 1.5, 1.8))
            start = rng.choice((702.0, 705.0, 710.0))
            step = rng.choice((15.0, 20.0, 25.0))
            count = rng.choice((4, 5, 6))
            vd = [start + k * step for k in range(count)]
            scale = rng.choice((0.9, 1.1, 1.3))
            slope = 1.602e-19 / (ideal * 1.381e-23 * 298.2)
            current = [sig3(scale * exp(slope * (v - start) / 1000)) for v in vd]
            params = dict(vd_mv=tuple(vd), i_ma=tuple(current))
            prompt = LAB_NOTE + (
                "ซีเนอร์ไดโอดต่อแบบไบแอสตรง I=I_s(e^{qV_d/(nk_BT)}−1)≈I_s e^{qV_d/(nk_BT)} เมื่อ V_d>700 mV "
                f"วัดได้ V_d (mV) = {listing(vd)} และ I (mA) = {listing(current)} "
                "ใช้กราฟเส้นตรง ln I กับ V_d (กำลังสองน้อยที่สุด) และ q=1.602×10⁻¹⁹ C, k_B=1.381×10⁻²³ J/K, T=298.2 K "
                "จงหา ideality factor n"
            )
            hint = r"\ln I=\frac{q}{nk_BT}V_d+\ln I_s\Rightarrow n=\frac{q}{k_BT\cdot\text{slope}}"
            value = q30.solve(**params)
            slips = (value * log(10), value * 298.2 / 25.05, 1 / value)
        elif n == 31:
            v_r, dv_r = rng.choice(((2.35, 0.05), (0.948, 0.007), (0.586, 0.005), (1.03, 0.007), (0.418, 0.004), (1.77, 0.02)))
            r, dr = rng.choice(((100.0, 1.0), (100.0, 2.0), (150.0, 1.5)))
            params = dict(v_r=v_r, dv_r=dv_r, r=r, dr=dr)
            prompt = (
                f"กระแสผ่านไดโอดหาจากความต่างศักย์คร่อมตัวต้านทาน R_z={r:g}±{dr:g} Ω ซึ่งวัดได้ V_R={v_r:g}±{dv_r:g} V "
                "จงหาค่าคลาดเคลื่อน ΔI ของกระแส I=V_R/R_z โดยรวมความคลาดเคลื่อนสัมพัทธ์แบบบวกกัน (mA)"
            )
            hint = r"\frac{\Delta I}{I}=\frac{\Delta V_R}{V_R}+\frac{\Delta R_z}{R_z}"
            current = v_r / r * 1000
            slips = (current * dv_r / v_r, current * dr / r, dv_r / dr * 1000)
        elif n == 32:
            r_z = rng.choice((100.0, 150.0))
            zener = rng.choice((1500.0, 2000.0, 3300.0, 5100.0))
            dynamic = rng.choice((20.0, 30.0, 40.0, 50.0))
            currents = sorted(rng.sample((1.5, 2.5, 4.0, 6.0, 8.0, 10.0), 4))
            vd = [sig3(zener + dynamic * c) for c in currents]
            vr = [sig3(c * r_z) for c in currents]
            order = list(range(4))
            rng.shuffle(order)
            vd, vr = [vd[k] for k in order], [vr[k] for k in order]
            params = dict(vd_mv=tuple(vd), vr_mv=tuple(vr), r_z=r_z)
            prompt = LAB_NOTE + (
                f"ซีเนอร์ไดโอดต่อแบบไบแอสผันกลับอนุกรมกับ R_z={r_z:g} Ω วัดได้ |V_d| (mV) = {listing(vd)} "
                f"และ V_R คร่อม R_z (mV) = {listing(vr)} ตามลำดับ "
                "จงหา dynamic resistance R_d=ΔV/ΔI จากสองจุดที่มี |V_d| สูงที่สุด (Ω)"
            )
            hint = r"I=\frac{V_R}{R_z},\quad R_d=\frac{V_{d,1}-V_{d,2}}{I_1-I_2}"
            value = q32.solve(**params)
            pairs = sorted(zip(vd, vr))
            (lo_v, lo_r), (lo2_v, lo2_r) = pairs[0], pairs[1]
            top_v, top_r = pairs[-1]
            slips = (top_v / (top_r / r_z), (lo2_v - lo_v) / ((lo2_r - lo_r) / r_z), value / r_z)
        elif n == 33:
            r_j = rng.choice((100.0, 150.0))
            r0 = rng.choice((50.0, 55.0, 60.0, 65.0, 75.0))
            offset = rng.choice((-8.0, -5.0, 0.0, 4.0))
            currents = [1.0 + k * rng.choice((0.6, 0.8, 1.0)) for k in range(rng.choice((4, 5)))]
            vds = [sig3(r0 * c + offset) for c in currents]
            vr = [sig3(c * r_j) for c in currents]
            params = dict(vds_mv=tuple(vds), vr_mv=tuple(vr), r_j=r_j)
            prompt = LAB_NOTE + (
                f"JFET ที่ V_GS=0 ทำงานในย่านโอห์มมิก กระแส I_DS หาจาก V_R คร่อม R_j={r_j:g} Ω "
                f"วัดได้ V_DS (mV) = {listing(vds)} และ V_R (mV) = {listing(vr)} "
                "จงหา R₀ จากความชันของกราฟ V_DS กับ I_DS (กำลังสองน้อยที่สุด) (Ω)"
            )
            hint = r"I_{DS}=\frac{V_R}{R_j},\quad R_0=\frac{\Delta V_{DS}}{\Delta I_{DS}}"
            value = q33.solve(**params)
            slips = (1000 / value, value / r_j, vds[-1] / (vr[-1] / r_j))
        elif n in (34, 35):
            r0 = rng.choice((55.0, 60.0, 65.0, 70.0))
            pinch = rng.choice((-1.6, -1.8, -2.0, -2.2))
            step = rng.choice((250.0, 300.0, 325.0))
            vgs = [-k * step for k in range(rng.choice((4, 5)))]
            if vgs[-1] / 1000 <= pinch * 0.8:
                continue
            r_ds = [sig3(r0 / (1 - v / 1000 / pinch)) for v in vgs]
            params = dict(vgs_mv=tuple(vgs), r_ds=tuple(r_ds))
            prompt = LAB_NOTE + (
                "ในย่านโอห์มมิก R_DS=R₀/(1−V_GS/V_P) วัดได้ "
                f"V_GS (mV) = {listing(vgs)} และ R_DS (Ω) = {listing(r_ds)} "
                "ใช้กราฟเส้นตรง 1/R_DS กับ V_GS (กำลังสองน้อยที่สุด) "
            )
            hint = r"\frac{1}{R_{DS}}=-\frac{1}{R_0V_P}V_{GS}+\frac{1}{R_0}"
            value = LAB_SOLVERS[n].solve(**params)
            slope_v, intercept = line_fit([v / 1000 for v in vgs], [1 / r for r in r_ds])
            if n == 34:
                prompt += "จงหาความต่างศักย์พินช์ออฟ V_P (V)"
                r_slope, r_intercept = line_fit([v / 1000 for v in vgs], r_ds)
                slips = (value / 2, -slope_v / intercept, -r_intercept / r_slope)
            else:
                prompt += "จงหา R₀ จากจุดตัดแกนตั้ง (Ω)"
                slips = (intercept * 1000, sum(r_ds) / len(r_ds), 1 / abs(slope_v))
        else:
            idss = rng.choice((12.0, 15.0, 18.0, 21.0))
            pinch = rng.choice((-1.5, -1.8, -2.0, -2.2))
            step = rng.choice((250.0, 300.0, 325.0))
            vgs = [-k * step for k in range(rng.choice((4, 5)))]
            if vgs[-1] / 1000 <= pinch * 0.85:
                continue
            vr = [sig3(idss * (1 - v / 1000 / pinch) ** 2 * 10) for v in vgs]
            params = dict(vgs_mv=tuple(vgs), vr_mv=tuple(vr), r_js=10.0)
            prompt = LAB_NOTE + (
                "JFET ในย่านอิ่มตัว I_DS=I_DSS(1−V_GS/V_P)² กระแสหาจาก V_R คร่อม R_js=10.0 Ω วัดได้ "
                f"V_GS (mV) = {listing(vgs)} และ V_R (mV) = {listing(vr)} "
                "ใช้กราฟเส้นตรง √I_DS กับ V_GS (กำลังสองน้อยที่สุด) "
            )
            hint = r"\sqrt{I_{DS}}=-\frac{\sqrt{I_{DSS}}}{V_P}V_{GS}+\sqrt{I_{DSS}}"
            value = LAB_SOLVERS[n].solve(**params)
            s_slope, s_intercept = line_fit(vgs, [sqrt(v / 10) for v in vr])
            l_slope, l_intercept = line_fit(vgs, [v / 10 for v in vr])
            if n == 36:
                prompt += "จงหา I_DSS (mA)"
                slips = (s_intercept, l_intercept, value * 10)
            else:
                prompt += "จงหา V_P (V)"
                slips = (value / 2, -l_intercept / l_slope / 1000, -s_slope / s_intercept * 1000)
        answer = LAB_SOLVERS[n].solve(**params)
        choices = [number(x) for x in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.semiconductor2569_q{n}_slip{i}", x) for i, x in enumerate(choices[1:], 1)
            ],
        )


def lab_type(n, title):
    return question_type(
        f"phys.tpho2569_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=LAB_TOPIC,
    )


LAB_TITLES = {
    28: "ค่าคลาดเคลื่อนจากมัลติมิเตอร์",
    29: "ความต่างศักย์จากวงจรแบ่งความต่างศักย์ 20 ตัวต้านทาน",
    30: "ideality factor ของไดโอดจากกราฟ ln I",
    31: "ค่าคลาดเคลื่อนของกระแสจากความต่างศักย์คร่อมตัวต้านทาน",
    32: "dynamic resistance ของซีเนอร์ไดโอด",
    33: "ความต้านทานช่องนำ R₀ ของ JFET จากย่านโอห์มมิก",
    34: "ความต่างศักย์พินช์ออฟจากกราฟ 1/R_DS",
    35: "ความต้านทาน R₀ จากกราฟ 1/R_DS",
    36: "กระแสอิ่มตัวสูงสุด I_DSS จากกราฟ √I_DS",
    37: "ความต่างศักย์พินช์ออฟจากกราฟ √I_DS",
}


@lab_type(28, LAB_TITLES[28])
class SemiconductorPart28(EngineSheet):
    def expr(self, rng):
        return lab_variant(28, rng)


@lab_type(29, LAB_TITLES[29])
class SemiconductorPart29(EngineSheet):
    def expr(self, rng):
        return lab_variant(29, rng)


@lab_type(30, LAB_TITLES[30])
class SemiconductorPart30(EngineSheet):
    def expr(self, rng):
        return lab_variant(30, rng)


@lab_type(31, LAB_TITLES[31])
class SemiconductorPart31(EngineSheet):
    def expr(self, rng):
        return lab_variant(31, rng)


@lab_type(32, LAB_TITLES[32])
class SemiconductorPart32(EngineSheet):
    def expr(self, rng):
        return lab_variant(32, rng)


@lab_type(33, LAB_TITLES[33])
class SemiconductorPart33(EngineSheet):
    def expr(self, rng):
        return lab_variant(33, rng)


@lab_type(34, LAB_TITLES[34])
class SemiconductorPart34(EngineSheet):
    def expr(self, rng):
        return lab_variant(34, rng)


@lab_type(35, LAB_TITLES[35])
class SemiconductorPart35(EngineSheet):
    def expr(self, rng):
        return lab_variant(35, rng)


@lab_type(36, LAB_TITLES[36])
class SemiconductorPart36(EngineSheet):
    def expr(self, rng):
        return lab_variant(36, rng)


@lab_type(37, LAB_TITLES[37])
class SemiconductorPart37(EngineSheet):
    def expr(self, rng):
        return lab_variant(37, rng)
