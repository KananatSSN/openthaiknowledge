"""Reviewed TPhO 23 theory and laboratory variants; laboratory draws use synthetic readings."""

from math import exp, floor, log, log10, pi, radians, sin, sqrt, tan
from decimal import Decimal, ROUND_HALF_UP

from otk.core.mistakes import named
from otk.core.registry import question_type
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sheets.tpho2567_physics import q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11

from otk.sheets.tpho2567_physics import q12, q13, q14, q15, q16, q17, q18, q19, q20
from otk.sheets.tpho2567_physics import q21, q22, q23, q24, q25, q26, q27, q28, q29, q30, q31, q32, q33
from otk.sheets.tpho2567_physics import q34, q35, q36, q37, q38, q39, q40, q41, q42, q43, q44

SOLVERS = (q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11)
TOPIC = "แรงดันบนลูกสูบ"


def number(value):
    exponent = floor(log10(abs(value)))
    mantissa = round(value / 10**exponent, 2)
    if abs(mantissa) >= 10:
        mantissa, exponent = mantissa / 10, exponent + 1
    return rf"{mantissa:.2f}\times10^{{{exponent}}}"


def variant(n, rng):
    while True:
        particles = rng.choice((3e19, 5e19, 8e19, 1e20, 1.2e20))
        temperature = rng.choice((250.0, 280.0, 300.0, 350.0, 400.0))
        mass = rng.choice((0.05, 0.08, 0.1, 0.15, 0.2))
        gravity = 9.8
        initial = rng.choice((0.05, 0.08, 0.1, 0.15))
        expansion = rng.choice((2.0, 2.5, 3.0, 4.0))
        position = initial * expansion
        thermal = particles * 1.38e-23 * temperature
        gas = f"แก๊สอุดมคติ N={particles:g} อนุภาค คง T={temperature:g} K ตลอดเวลา ใช้ k=1.38×10⁻²³ J/K ภายนอกเป็นสุญญากาศ ลูกสูบไร้แรงเสียดทาน "
        if n == 1:
            params = dict(particles=particles, temperature=temperature, position=position)
            prompt = (
                gas + f"แบบจำลองสมดุลให้ P=NkT/(Ax) เมื่อ x={position:g} m จงหาแรงที่แก๊สกระทำต่อลูกสูบ (N)"
            )
            hint = r"F=PA=NkT/x"
            value = q01.solve(**params)
            slips = (thermal * position, value * 2, value / 2)
        elif n in (2, 3):
            params = dict(
                particles=particles, temperature=temperature, initial=initial, position=position
            )
            common = (
                gas
                + f"วางแนวนอน เริ่มหยุดนิ่งที่ a={initial:g} m แล้วขยายถึง x={position:g} m ใช้แรงสมดุล F=NkT/x "
            )
            if n == 2:
                prompt = common + "จงหางานที่แก๊สทำต่อลูกสูบ (J)"
                hint = r"W=\int_a^x NkT\,dx/x"
                value = q02.solve(**params)
                slips = (
                    thermal * (expansion - 1),
                    thermal * log10(expansion),
                    thermal * log(expansion) / 2,
                )
            else:
                params["mass"] = mass
                prompt = common + f"ลูกสูบมี M={mass:g} kg จงหาอัตราเร็วที่ตำแหน่ง x (m/s)"
                hint = r"\frac12Mv^2=NkT\ln(x/a)"
                value = q03.solve(**params)
                slips = (
                    value / sqrt(2),
                    value * sqrt(2),
                    sqrt(2 * thermal * (expansion - 1) / mass),
                )
        elif n in (4, 5, 11):
            params = dict(particles=particles, temperature=temperature, mass=mass, gravity=gravity)
            common = (
                gas + f"วางแนวดิ่ง แก๊สอยู่ใต้ลูกสูบมวล M={mass:g} kg ใช้ g=9.8 m/s² ตำแหน่ง x วัดจากก้นภาชนะ "
            )
            b = thermal / (mass * gravity)
            if n == 4:
                prompt = common + "จงหาความสูงสมดุล b (m)"
                hint = r"NkT/b=Mg"
                value = q04.solve(**params)
                slips = (thermal / (mass * gravity**2), b * 2, b / 2)
            elif n == 5:
                prompt = (
                    common
                    + "ให้ลูกสูบสั่นเล็กน้อยรอบสมดุลโดยแก๊สยังคงอุณหภูมิคงที่ จงหาความถี่เชิงมุมไม่หน่วง ω (rad/s)"
                )
                hint = r"\omega^2=g/b,\quad b=NkT/(Mg)"
                value = q05.solve(**params)
                slips = (value / (2 * pi), value * sqrt(1.4), value**2)
            else:
                amplitude = rng.choice((0.002, 0.004, 0.006, 0.008))
                if amplitude / b > 0.05:
                    continue
                prompt = (
                    common
                    + f"เกิดการสั่นหน่วงอ่อนเริ่มต้นด้วยแอมพลิจูด A₀={amplitude:g} m และไม่มีแรงขับ เมื่อเวลาผ่านไปนาน x เข้าใกล้ค่าใด (m)"
                )
                hint = r"\delta(t)\to0,\quad x\to b=NkT/(Mg)"
                value = q11.solve(**params)
                slips = (value + amplitude, value - amplitude, value / 2)
        elif n in (6, 7):
            incident = rng.choice((400.0, 500.0, 600.0, 800.0))
            piston = rng.choice((1.0, 2.0, 4.0, 8.0))
            params = dict(incident=incident, piston=piston)
            common = f"อนุภาควิ่งตาม +x ด้วย u={incident:g} m/s ชนยืดหยุ่นกับลูกสูบที่วิ่งตาม +x ด้วย v={piston:g} m/s ให้ M≫m จนใช้ขีดจำกัดกำแพงหนัก และ u>2v "
            if n == 6:
                prompt = common + "อนุภาคสะท้อนไปทาง −x จงหาขนาดอัตราเร็วสะท้อน (m/s)"
                hint = r"u_{\rm left}=u-2v"
                value = q06.solve(**params)
                slips = (incident, incident + 2 * piston, incident - piston)
            else:
                particle_mass = rng.choice((2e-26, 3e-26, 4.65e-26, 6e-26))
                params["particle_mass"] = particle_mass
                prompt = common + f"มวลอนุภาค m={particle_mass:g} kg จงหาขนาดอิมพัลส์ที่ลูกสูบได้รับ (kg m/s)"
                hint = r"\Delta p=2m(u-v)"
                value = q07.solve(**params)
                slips = (
                    particle_mass * (incident - piston),
                    2 * particle_mass * incident,
                    2 * particle_mass * (incident + piston),
                )
        elif n == 8:
            expansion = rng.choice((2.0, 2.5, 3.0))
            mass_ratio = rng.choice((1e-5, 4e-5, 1e-4, 4e-4, 9e-4))
            params = dict(
                particles=particles,
                temperature=temperature,
                expansion=expansion,
                mass_ratio=mass_ratio,
            )
            prompt = (
                gas
                + f"วางแนวนอน กำหนด r=Mgas/M={mass_ratio:g} และขยายจาก a ถึง λa โดย λ={expansion:g} แบบจำลองอันดับแรกให้ F′=(NkT/x)[1−(4/√π)√r√ln(x/a)] ซึ่งใช้ความเร็วจากแรงสมดุล จงหางาน W′ ในการขยายนี้ (J)"
            )
            hint = r"W^{\prime}=NkT\ln\lambda\left[1-\frac83\sqrt{\frac{\ln\lambda}{\pi}}\sqrt r\right]"
            value = q08.solve(**params)
            equilibrium = thermal * log(expansion)
            slips = (
                equilibrium,
                equilibrium - (equilibrium - value) / 2,
                equilibrium - 2 * (equilibrium - value),
            )
        elif n == 9:
            mass_ratio = rng.choice((1e-5, 4e-5, 1e-4, 4e-4, 9e-4))
            params = dict(mass_ratio=mass_ratio)
            prompt = f"ลูกสูบแนวดิ่งมีแก๊สคงอุณหภูมิ ใช้ P′=P(1−8ẋ/(πvg)), vg=√(8kT/(πm)), Mgas=Nm และ r=Mgas/M={mass_ratio:g}≪1 เมื่อลิเนียไรซ์รอบ b=NkT/(Mg) ได้ δ̈+2γωδ̇+ω²δ=0 โดย ω²=NkT/(Mb²) จงหา γ"
            hint = r"\gamma=\sqrt{2r/\pi}"
            value = q09.solve(**params)
            slips = (2 * value, value / 2, sqrt(2 / pi) * mass_ratio)
        else:
            amplitude = rng.choice((0.005, 0.01, 0.015, 0.02))
            damping = rng.choice((0.005, 0.01, 0.015, 0.02))
            frequency = rng.choice((2.0, 4.0, 5.0, 6.0))
            time = rng.choice((10.0, 15.0, 20.0, 30.0))
            params = dict(amplitude=amplitude, damping=damping, frequency=frequency, time=time)
            prompt = f"ซองแอมพลิจูดการสั่นหน่วงอ่อนเป็นไปตาม dA/dt=−γωA มี A₀={amplitude:g} m, γ={damping:g}, ω={frequency:g} rad/s จงหา A เมื่อ t={time:g} s"
            hint = r"A(t)=A_0e^{-\gamma\omega t}"
            value = q10.solve(**params)
            slips = (
                amplitude * exp(-2 * damping * frequency * time),
                amplitude * exp(-damping * time),
                amplitude * exp(damping * frequency * time),
            )
        answer = SOLVERS[n - 1].solve(**params)
        choices = [number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.piston2567_q{n:02}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


class PistonSheet(WordProblem):
    sheet_id = "tpho2567_physics"
    sheet = "ฟิสิกส์โอลิมปิกระดับชาติ ครั้งที่ 23 (2567)"


def register(n, title):
    return question_type(
        f"phys.tpho2567_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=TOPIC,
    )


@register(1, "แรงจากแก๊สไอโซเทอร์มอล")
class PistonPart1(PistonSheet):
    def expr(self, rng):
        return variant(1, rng)


@register(2, "งานไอโซเทอร์มอลที่กระทำต่อลูกสูบ")
class PistonPart2(PistonSheet):
    def expr(self, rng):
        return variant(2, rng)


@register(3, "อัตราเร็วลูกสูบแนวนอน")
class PistonPart3(PistonSheet):
    def expr(self, rng):
        return variant(3, rng)


@register(4, "ตำแหน่งสมดุลลูกสูบแนวดิ่ง")
class PistonPart4(PistonSheet):
    def expr(self, rng):
        return variant(4, rng)


@register(5, "ความถี่การสั่นไอโซเทอร์มอลเล็กน้อย")
class PistonPart5(PistonSheet):
    def expr(self, rng):
        return variant(5, rng)


@register(6, "อัตราเร็วสะท้อนจากลูกสูบหนักที่เคลื่อนที่")
class PistonPart6(PistonSheet):
    def expr(self, rng):
        return variant(6, rng)


@register(7, "อิมพัลส์ที่อนุภาคถ่ายให้ลูกสูบ")
class PistonPart7(PistonSheet):
    def expr(self, rng):
        return variant(7, rng)


@register(8, "งานที่แก้ด้วยความดันไดนามิก")
class PistonPart8(PistonSheet):
    def expr(self, rng):
        return variant(8, rng)


@register(9, "แฟกเตอร์การหน่วงจากมวลแก๊ส")
class PistonPart9(PistonSheet):
    def expr(self, rng):
        return variant(9, rng)


@register(10, "ซองแอมพลิจูดของลูกสูบหน่วง")
class PistonPart10(PistonSheet):
    def expr(self, rng):
        return variant(10, rng)


@register(11, "ตำแหน่งลูกสูบหลังการหน่วงเป็นเวลานาน")
class PistonPart11(PistonSheet):
    def expr(self, rng):
        return variant(11, rng)


def zpinch_number(value):
    """Three significant figures with stable half-up ties for authored data."""
    # Discard floating-point noise beyond twelve significant figures.
    decimal_value = Decimal(f"{value:.12g}")
    exponent = decimal_value.adjusted()
    rounded = decimal_value.quantize(Decimal(1).scaleb(exponent - 2), rounding=ROUND_HALF_UP)
    exponent = rounded.adjusted()
    mantissa = rounded.scaleb(-exponent)
    return rf"{mantissa:.2f}\times10^{{{exponent}}}"


ZPINCH_TOPIC = "สมดุลพลาสมาแบบแซดพินช์"
ZPINCH_SOLVERS = (q12, q13, q14, q15, q16, q17, q18, q19, q20)


def zpinch_variant(n, rng):
    while True:
        current = rng.choice((2e5, 3e5, 4e5, 5e5, 6e5))
        radius = rng.choice((0.08e-3, 0.1e-3, 0.12e-3, 0.15e-3))
        radial = radius * rng.choice((0.25, 0.5, 0.75))
        common = f"ลำพลาสมาทรงกระบอกยาวมาก รัศมี a={radius:g} m มีกระแส I={current:g} A ตาม +z กระจายความหนาแน่นกระแสสม่ำเสมอ ใช้ μ₀=4π×10⁻⁷ H/m "
        if n == 12:
            params = dict(current=current, radius=radius, radial=radial)
            prompt = common + f"จงหาขนาดสนาม B ที่ r={radial:g} m ภายในลำ โดย r วัดออกจากแกน (T)"
            hint = r"B(2\pi r)=\mu_0 I(r^2/a^2)"
            value = q12.solve(**params)
            slips = (value * radius**2 / radial**2, value * radius / radial, value / 2)
        elif n == 13:
            thickness = radius * rng.choice((0.001, 0.002, 0.004))
            angle = rng.choice((0.002, 0.005, 0.01))
            length = rng.choice((0.005, 0.01, 0.02))
            params = dict(
                current=current,
                radius=radius,
                radial=radial,
                thickness=thickness,
                angle=angle,
                length=length,
            )
            prompt = (
                common
                + f"เซลล์เล็กที่ r={radial:g} m มี Δr={thickness:g} m, Δθ={angle:g} rad, Δℓ={length:g} m ใช้พื้นที่หน้าตัด rΔθΔr และสนามที่กึ่งกลางเซลล์ จงหาแรงแม่เหล็กบีบเข้าหาแกนที่กระทำต่อเซลล์ตามการประมาณนี้ (N)"
            )
            hint = r"\Delta F=J(r\Delta\theta\Delta r)\Delta\ell B,\quad J=I/(\pi a^2)"
            value = q13.solve(**params)
            slips = (2 * value, value / 2, value * radius**2 / radial**2)
        elif n == 14:
            params = dict(current=current, radius=radius)
            prompt = (
                common
                + "นิยาม dp/dr=−Cr และ J=I/(πa²) จากสมดุล dp/dr=−JB(r) โดย B(r)=μ₀Ir/(2πa²) จงหาสัมประสิทธิ์ C (Pa/m²)"
            )
            hint = r"C=\frac{\mu_0 I^2}{2\pi^2a^4},\quad\beta=\frac{\mu_0}{2\pi^2}"
            value = q14.solve(**params)
            slips = (value / 2, 2 * value, value * pi)
        elif n == 15:
            params = dict(current=current, radius=radius, radial=radial)
            prompt = (
                common
                + f"มีสนามภายใน B(r)=μ₀Ir/(2πa²) และแรงแม่เหล็กชี้เข้าหาแกน จงหา dp/dr แบบมีเครื่องหมายที่ r={radial:g} m โดยพิกัด r เพิ่มออกจากแกน (Pa/m)"
            )
            hint = r"\frac{dp}{dr}=-JB=-\frac{\mu_0I^2r}{2\pi^2a^4}"
            value = q15.solve(**params)
            slips = (-value, value / 2, 2 * value)
        elif n == 16:
            params = dict(current=current, radius=radius, radial=radial)
            prompt = (
                common + f"สมดุลให้ dp/dr=−μ₀I²r/(2π²a⁴) และที่ขอบ p(a)=0 จงหา p ที่ r={radial:g} m (Pa)"
            )
            hint = r"p(r)=\int_r^a\frac{\mu_0I^2s}{2\pi^2a^4}\,ds"
            value = q16.solve(**params)
            central = 1e-7 * current**2 / (pi * radius**2)
            slips = (central, value / 2, central * (1 - radial / radius))
        elif n == 17:
            params = dict(current=current, radius=radius)
            prompt = (
                common
                + "ให้ p(r)=μ₀I²(a²−r²)/(4π²a⁴) จงหาความดันเฉลี่ยเชิงปริมาตร ⟨p⟩ โดยถ่วงด้วย dV=2πrℓdr (Pa)"
            )
            hint = r"\langle p\rangle=\frac{\int_0^a p(r)2\pi r\,dr}{\pi a^2}"
            value = q17.solve(**params)
            slips = (2 * value, 4 * value / 3, value / 2)
        elif n == 18:
            separation_fm = rng.choice((60.0, 80.0, 100.0, 120.0, 150.0))
            params = dict(separation_fm=separation_fm)
            prompt = f"ใช้แบบจำลองประมาณเชิงคลาสสิกตามเกณฑ์ที่กำหนด: ผลรวมพลังงานจลน์เฉลี่ยของนิวเคลียสไฮโดรเจนสองตัว 2×(3kT/2) เท่ากับพลังงานกำแพงคูลอมบ์ e²/(4πε₀s) เมื่อ s={separation_fm:g} fm โดย 1 fm=10⁻¹⁵ m ใช้ e=1.60×10⁻¹⁹ C, ε₀=8.85×10⁻¹² F/m, k=1.38×10⁻²³ J/K จงหา T ในแบบจำลองนี้ (K)"
            hint = r"3kT=e^2/(4\pi\epsilon_0s)"
            value = q18.solve(**params)
            slips = (2 * value, 3 * value, value / 2)
        else:
            density_cm = rng.choice((5e16, 8e16, 1e17, 1.2e17, 1.5e17))
            radius_mm = rng.choice((0.08, 0.1, 0.12, 0.15, 0.2))
            temperature = rng.choice((4e7, 5e7, 5.56e7, 6e7, 8e7))
            params = dict(density_cm=density_cm, radius_mm=radius_mm, temperature=temperature)
            plasma = f"พลาสมาไฮโดรเจนแตกตัวสมบูรณ์ มีไอออนประจุ +e กับอิเล็กตรอนจำนวนเท่ากัน อุณหภูมิสม่ำเสมอ T={temperature:g} K ความหนาแน่นเชิงเส้นอิเล็กตรอน λe={density_cm:g} cm⁻¹ และรัศมี a={radius_mm:g} mm ให้ทั้งสองชนิดเป็นแก๊สอุดมคติที่ T เดียวกัน ใช้ k=1.38×10⁻²³ J/K "
            if n == 19:
                prompt = plasma + "จงหาความดันแก๊สเฉลี่ย ⟨p⟩ (Pa)"
                hint = r"\langle p\rangle=\frac{2(100\lambda_e)kT}{\pi(a\times10^{-3})^2}"
                value = q19.solve(**params)
                slips = (value / 2, value / 100, value * 100)
            else:
                prompt = (
                    plasma
                    + "กระแสตามแกนกระจายสม่ำเสมอมีความดันแม่เหล็กเฉลี่ย μ₀I²/(8π²a²) เมื่อใช้ a เป็นเมตร จงหาขนาด I ที่สมดุลความดันเฉลี่ย โดย μ₀=4π×10⁻⁷ H/m (A)"
                )
                hint = r"\frac{\mu_0I^2}{8\pi^2a^2}=\frac{2(100\lambda_e)kT}{\pi a^2}"
                value = q20.solve(**params)
                slips = (value / sqrt(2), value * sqrt(2), value / 10)
        answer = ZPINCH_SOLVERS[n - 12].solve(**params)
        choices = [zpinch_number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.zpinch2567_q{n}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


def zpinch_type(n, title):
    return question_type(
        f"phys.tpho2567_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=ZPINCH_TOPIC,
    )


@zpinch_type(12, "สนามแม่เหล็กภายในลำพลาสมา")
class ZPinchPart12(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(12, rng)


@zpinch_type(13, "แรงแม่เหล็กต่อชิ้นปริมาตรพลาสมา")
class ZPinchPart13(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(13, rng)


@zpinch_type(14, "สัมประสิทธิ์กราเดียนต์ความดัน")
class ZPinchPart14(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(14, rng)


@zpinch_type(15, "กราเดียนต์ความดันแบบมีเครื่องหมาย")
class ZPinchPart15(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(15, rng)


@zpinch_type(16, "ความดันที่รัศมีภายในลำพลาสมา")
class ZPinchPart16(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(16, rng)


@zpinch_type(17, "ความดันเฉลี่ยเชิงปริมาตรของลำพลาสมา")
class ZPinchPart17(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(17, rng)


@zpinch_type(18, "อุณหภูมิจากแบบจำลองกำแพงคูลอมบ์")
class ZPinchPart18(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(18, rng)


@zpinch_type(19, "ความดันแก๊สจากความหนาแน่นเชิงเส้นอิเล็กตรอน")
class ZPinchPart19(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(19, rng)


@zpinch_type(20, "กระแสที่สมดุลความดันเฉลี่ยของพลาสมา")
class ZPinchPart20(PistonSheet):
    def expr(self, rng):
        return zpinch_variant(20, rng)


MATTER_TOPIC = "สมบัติของสสารจากค่าคงตัวมูลฐาน"
MATTER_SOLVERS = (q21, q22, q23, q24, q25, q26, q27, q28, q29, q30, q31, q32, q33)
MATTER_CONSTANTS = (
    "ใช้ mₑ=9.11×10⁻³¹ kg, e=1.60×10⁻¹⁹ C, ε₀=8.85×10⁻¹² F/m, "
    "h=6.63×10⁻³⁴ J·s, 1 eV=1.602×10⁻¹⁹ J, 1 Å=10⁻¹⁰ m "
)
MOUNTAIN = (
    "ภูเขาสูงสุดเมื่อพลังงานศักย์โน้มถ่วงที่ใช้ยกหนึ่งโมเลกุลจากฐานขึ้นยอดเท่ากับความร้อนแฝงหลอมเหลวต่อโมเลกุล "
    "ประมาณมวลนิวตรอนเท่ามวลโปรตอน mₚ=1.67×10⁻²⁷ kg ใช้ g คงที่ "
)


def eta_text(eta):
    return "η=2π" if eta == 2 * pi else f"η={eta:g}"


def matter_variant(n, rng):
    while True:
        eta = rng.choice((3.0, 4.0, 5.0, 2 * pi))
        radius_ang = rng.choice((0.3, 0.4, 0.529, 0.8, 1.0))
        confined = (
            "แบบจำลองการกักขัง: อิเล็กตรอนในอะตอมไฮโดรเจนเคลื่อนที่ภายในทรงกลมรัศมี r รอบโปรตอนที่ถือว่าอยู่นิ่ง "
            "ความยาวคลื่นเดอบรอยล์ λ=ηr (λ=h/p) "
        )
        if n in (21, 22):
            params = dict(eta=eta, radius_ang=radius_ang)
            stem = confined + MATTER_CONSTANTS + f"เมื่อ {eta_text(eta)} และ r={radius_ang:g} Å "
            value = MATTER_SOLVERS[n - 21].solve(**params)
            kinetic_ev = q21.solve(**params)
            if n == 21:
                prompt = stem + "จงหาพลังงานจลน์ Eₖ ของอิเล็กตรอน (eV)"
                hint = r"E_k=\frac{p^2}{2m_e}=\frac{h^2}{2m_e\eta^2r^2}"
                slips = (value * eta**2, value * 2, value / (4 * pi * pi))
            else:
                prompt = stem + "จงหาพลังงานรวม E=Eₖ+U ของอะตอม โดย U เป็นพลังงานศักย์ไฟฟ้า (eV)"
                hint = r"E=\frac{h^2}{2m_e\eta^2r^2}-\frac{e^2}{4\pi\epsilon_0r}"
                potential = value - kinetic_ev
                slips = (kinetic_ev - potential, potential, kinetic_ev * eta**2 + potential)
        elif n == 23:
            params = dict(eta=eta)
            prompt = (
                confined
                + MATTER_CONSTANTS
                + f"เมื่อ {eta_text(eta)} จงหารัศมี r ที่ทำให้พลังงานรวม E(r)=h²/(2mₑη²r²)−e²/(4πε₀r) ต่ำสุด (Å)"
            )
            hint = r"\frac{dE}{dr}=0\Rightarrow r_{min}=\frac{4\pi\epsilon_0h^2}{\eta^2m_ee^2}"
            value = q23.solve(**params)
            slips = (value / 2, value * 2, value * eta)
        elif n == 24:
            scale = rng.choice((1.0, 4.0, 0.25, 2.0, 0.5))
            params = dict(scale=scale)
            prompt = (
                confined
                + "พลังงานรวม E(r)=h²/(2mₑη²r²)−e²/(4πε₀r) "
                + f"จงหาค่า η (ไม่มีหน่วย) ที่ทำให้รัศมีซึ่งพลังงานรวมต่ำสุดเท่ากับ {scale:g} เท่าของรัศมีบอร์ a₀=ε₀h²/(πmₑe²)"
            )
            hint = r"r_{min}=\frac{4\pi\epsilon_0h^2}{\eta^2m_ee^2}=k\,\frac{\epsilon_0h^2}{\pi m_ee^2}\Rightarrow\eta^2=\frac{4\pi^2}{k}"
            value = q24.solve(**params)
            slips = (4 * pi * pi / scale, 2 * sqrt(pi / scale), pi / sqrt(scale))
        elif n == 25:
            charge = rng.choice((2, 3, 4, 5))
            params = dict(charge=charge)
            prompt = (
                "แบบจำลองการกักขังใช้ λ=2πr กับไอออนคล้ายไฮโดรเจนที่มีอิเล็กตรอนตัวเดียวรอบนิวเคลียสประจุ "
                f"+Ze เมื่อ Z={charge} นิวเคลียสหนักมากจึงอยู่นิ่ง พลังงานรวม E(r)=h²/(8π²mₑr²)−Ze²/(4πε₀r) "
                + MATTER_CONSTANTS
                + "จงหาพลังงานยึดเหนี่ยว −E ที่จุดต่ำสุดของ E(r) (eV)"
            )
            hint = r"E_{min}=-\frac{Z^2m_ee^4}{8\epsilon_0^2h^2}"
            value = q25.solve(**params)
            slips = (2 * value, value / charge, value * charge)
        elif n == 26:
            params = dict(radius_ang=radius_ang)
            prompt = (
                "อิเล็กตรอนถูกกักขังในทรงกลมรัศมี r ด้วยความยาวคลื่นเดอบรอยล์ λ=2πr จึงมี Eₖ=h²/(8π²mₑr²) "
                "ความดันที่อิเล็กตรอนดันออกคือ Pₛ=−dEₖ/dV เมื่อ V=4πr³/3 "
                + MATTER_CONSTANTS
                + f"จงหา Pₛ เมื่อ r={radius_ang:g} Å (Pa)"
            )
            hint = r"P_s=-\frac{dE_k}{dV}=\frac{h^2}{16\pi^3m_er^5}"
            value = q26.solve(**params)
            slips = (value * 1.5, value * 4, value / 2)
        elif n in (27, 28):
            mass_number = rng.choice((12, 28, 40, 56, 60, 100))
            lattice = (
                "โมเลกุลเลขมวล A ทำตัวเป็นลูกบอลแข็งรัศมี R=fa₀ เรียงชิดกันเป็นผลึกแบบลูกบาศก์อย่างง่าย "
                "(ลูกบาศก์ด้านยาว 2R บรรจุหนึ่งโมเลกุล) ประมาณมวลนิวตรอนเท่ามวลโปรตอน mₚ=1.67×10⁻²⁷ kg "
                "ใช้ a₀=0.529×10⁻¹⁰ m "
            )
            if n == 27:
                factor = rng.choice((2.0, 2.5, 3.0, 3.5, 4.0))
                params = dict(mass_number=mass_number, factor=factor)
                prompt = lattice + f"เมื่อ A={mass_number} และ f={factor:g} จงหาความหนาแน่นของผลึก (kg/m³)"
                hint = r"\rho=\frac{Am_p}{(2fa_0)^3}"
                value = q27.solve(**params)
                slips = (value * 6 / pi, value * 8, value / 2)
            else:
                params = dict(mass_number=mass_number)
                prompt = (
                    lattice
                    + f"ประมาณ f≈1.5A^(1/5) เมื่อ A={mass_number} จงหาความหนาแน่นของผลึก (g/cm³)"
                )
                hint = r"\rho=\frac{A^{2/5}m_p}{27a_0^3},\quad 1\ \mathrm{kg/m^3}=10^{-3}\ \mathrm{g/cm^3}"
                value = q28.solve(**params)
                slips = (value * 8, value * 2.25, value * pi / 6)
        elif n == 29:
            latent_kj = rng.choice((100.0, 156.0, 200.0, 300.0, 400.0))
            mass_number = rng.choice((28, 40, 60, 100))
            params = dict(latent_kj=latent_kj, mass_number=mass_number)
            prompt = (
                f"ของแข็งที่โมเลกุลมีเลขมวล A={mass_number} มีความร้อนแฝงหลอมเหลว {latent_kj:g} kJ/kg "
                "ประมาณมวลโมเลกุลเป็น Amₚ โดย mₚ=1.67×10⁻²⁷ kg ใช้ 1 eV=1.602×10⁻¹⁹ J "
                "และพลังงานริดเบิร์ก Rᵧ=13.6 eV เขียนความร้อนแฝงต่อโมเลกุลเป็น E₁=βRᵧ จงหา β"
            )
            hint = r"\beta=\frac{L\,Am_p}{R_y}"
            value = q29.solve(**params)
            slips = (value / 1000, value * 13.6, value / mass_number)
        elif n in (30, 31):
            mass_number = rng.choice((28, 40, 60, 100))
            gravity = rng.choice((1.6, 3.7, 9.8))
            if n == 30:
                beta = rng.choice((0.005, 0.0072, 0.01, 0.02))
                params = dict(beta=beta, mass_number=mass_number, gravity=gravity)
                prompt = (
                    MOUNTAIN
                    + f"ภูเขาทำจากโมเลกุลเลขมวล A={mass_number} ที่มีความร้อนแฝงหลอมเหลวต่อโมเลกุล βRᵧ "
                    f"โดย β={beta:g}, Rᵧ=13.6 eV, 1 eV=1.602×10⁻¹⁹ J และ g={gravity:g} m/s² "
                    "จงหาความสูงสูงสุดของภูเขาวัดจากฐาน (km)"
                )
                hint = r"Am_pgH=\beta R_y\Rightarrow H=\frac{\beta R_y}{Am_pg}"
                value = q30.solve(**params)
                slips = (value * mass_number, value * 1000, value / 13.6)
            else:
                latent_kj = rng.choice((100.0, 156.0, 200.0, 300.0, 400.0))
                mass_number = rng.choice((28, 40, 60))
                params = dict(latent_kj=latent_kj, mass_number=mass_number, gravity=gravity)
                prompt = (
                    MOUNTAIN
                    + f"ภูเขาทำจากโมเลกุลเลขมวล A={mass_number} ความร้อนแฝงหลอมเหลว {latent_kj:g} kJ/kg "
                    f"และ g={gravity:g} m/s² จงหาความสูงสูงสุดของภูเขาวัดจากฐาน (km)"
                )
                hint = r"Am_pgH=L\,Am_p\Rightarrow H=\frac{L}{g}"
                value = q31.solve(**params)
                slips = (value * 13.6, value * mass_number, value * 2)
        elif n == 32:
            beta = rng.choice((0.005, 0.0072, 0.01, 0.02))
            factor = rng.choice((2.5, 3.0, 3.79, 4.0))
            total = rng.choice((1e50, 3.8e50, 1e51, 3.59e51, 1e52))
            mass_number = rng.choice((28, 60, 100))
            params = dict(beta=beta, factor=factor, total_mass_number=total, mass_number=mass_number)
            prompt = (
                "ดาวเคราะห์ทรงกลมทั้งดวงเป็นผลึกลูกบาศก์อย่างง่ายของโมเลกุลเลขมวล A รัศมีโมเลกุล R=fa₀ "
                "(ลูกบาศก์ด้านยาว 2R ต่อหนึ่งโมเลกุล) ผลรวมเลขมวลของทั้งดวงคือ N มวลดาว M=Nmₚ "
                "ความสูงภูเขาสูงสุดคือ H=βRᵧ/(Amₚg) โดย g=GM/R²ₚ ที่ผิวดาวรัศมี Rₚ และ Rᵧ=e²/(8πε₀a₀) "
                f"เมื่อ β={beta:g}, f={factor:g}, N={total:.3g}, A={mass_number} "
                "ใช้ e=1.60×10⁻¹⁹ C, ε₀=8.85×10⁻¹² F/m, G=6.67×10⁻¹¹ N·m²/kg², mₚ=1.67×10⁻²⁷ kg "
                "จงหา H/a₀ (ไม่มีหน่วย)"
            )
            hint = r"\frac{H}{a_0}=\frac{1}{8\pi}\left(\frac{6}{\pi}\right)^{2/3}\frac{\beta f^2}{N^{1/3}A^{5/3}}\frac{e^2}{\epsilon_0Gm_p^2}"
            value = q32.solve(**params)
            slips = (value / (6 / pi) ** (2 / 3), value / factor, value * mass_number)
        else:
            masses = (0.073e24, 0.33e24, 0.64e24, 4.9e24, 6.0e24, 1.9e27)
            home_mass, other_mass = rng.sample(masses, 2)
            params = dict(home_mass=home_mass, other_mass=other_mass)
            prompt = (
                "ดาวเคราะห์สองดวงทำจากผลึกซิลิกอนไดออกไซด์ชนิดเดียวกัน (β, f และ A เท่ากัน) "
                "ความสูงภูเขาสูงสุดเป็นไปตาม H/a₀∝βf²/(N^(1/3)A^(5/3)) โดย N=M/mₚ "
                f"ดาว P มีมวล {home_mass:.2g} kg ดาว Q มีมวล {other_mass:.2g} kg จงหา H_Q/H_P"
            )
            hint = r"\frac{H_Q}{H_P}=\left(\frac{N_P}{N_Q}\right)^{1/3}=\left(\frac{M_P}{M_Q}\right)^{1/3}"
            value = q33.solve(**params)
            ratio = home_mass / other_mass
            slips = (ratio ** 0.5, ratio ** (2 / 3), ratio ** (-1 / 3))
        answer = MATTER_SOLVERS[n - 21].solve(**params)
        choices = [zpinch_number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.matter2567_q{n}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


def matter_type(n, title):
    return question_type(
        f"phys.tpho2567_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=MATTER_TOPIC,
    )


MATTER_TITLES = {
    21: "พลังงานจลน์ของอิเล็กตรอนที่ถูกกักขัง",
    22: "พลังงานรวมของอะตอมไฮโดรเจนแบบกักขัง",
    23: "รัศมีที่ทำให้พลังงานรวมต่ำสุด",
    24: "ค่า η ที่ให้รัศมีต่ำสุดเท่ากับรัศมีบอร์",
    25: "พลังงานริดเบิร์กของไอออนคล้ายไฮโดรเจน",
    26: "ความดันจากการกักขังอิเล็กตรอน",
    27: "ความหนาแน่นของผลึกลูกบอลแข็ง",
    28: "ความหนาแน่นผลึกเมื่อ f=1.5A^(1/5)",
    29: "ความร้อนแฝงต่อโมเลกุลในหน่วยริดเบิร์ก",
    30: "ความสูงภูเขาสูงสุดจาก β",
    31: "ความสูงภูเขาสูงสุดจากความร้อนแฝง",
    32: "ความสูงภูเขาสูงสุดต่อรัศมีบอร์",
    33: "อัตราส่วนความสูงภูเขาบนดาวสองดวง",
}


@matter_type(21, MATTER_TITLES[21])
class MatterPart21(PistonSheet):
    def expr(self, rng):
        return matter_variant(21, rng)


@matter_type(22, MATTER_TITLES[22])
class MatterPart22(PistonSheet):
    def expr(self, rng):
        return matter_variant(22, rng)


@matter_type(23, MATTER_TITLES[23])
class MatterPart23(PistonSheet):
    def expr(self, rng):
        return matter_variant(23, rng)


@matter_type(24, MATTER_TITLES[24])
class MatterPart24(PistonSheet):
    def expr(self, rng):
        return matter_variant(24, rng)


@matter_type(25, MATTER_TITLES[25])
class MatterPart25(PistonSheet):
    def expr(self, rng):
        return matter_variant(25, rng)


@matter_type(26, MATTER_TITLES[26])
class MatterPart26(PistonSheet):
    def expr(self, rng):
        return matter_variant(26, rng)


@matter_type(27, MATTER_TITLES[27])
class MatterPart27(PistonSheet):
    def expr(self, rng):
        return matter_variant(27, rng)


@matter_type(28, MATTER_TITLES[28])
class MatterPart28(PistonSheet):
    def expr(self, rng):
        return matter_variant(28, rng)


@matter_type(29, MATTER_TITLES[29])
class MatterPart29(PistonSheet):
    def expr(self, rng):
        return matter_variant(29, rng)


@matter_type(30, MATTER_TITLES[30])
class MatterPart30(PistonSheet):
    def expr(self, rng):
        return matter_variant(30, rng)


@matter_type(31, MATTER_TITLES[31])
class MatterPart31(PistonSheet):
    def expr(self, rng):
        return matter_variant(31, rng)


@matter_type(32, MATTER_TITLES[32])
class MatterPart32(PistonSheet):
    def expr(self, rng):
        return matter_variant(32, rng)


@matter_type(33, MATTER_TITLES[33])
class MatterPart33(PistonSheet):
    def expr(self, rng):
        return matter_variant(33, rng)


LAB_TOPIC = "แรงเสียดทานจากการหมุนบนรางคู่"
LAB_SOLVERS = (q34, q35, q36, q37, q38, q39, q40, q41, q42, q43, q44)
LAB_NOTE = "ข้อมูลสังเคราะห์จากการทดลองรางคู่ "


def _pairs(xs, ys):
    return "; ".join(f"{x:g}:{y:g}" for x, y in zip(xs, ys))


def _rolling_times(rng, angles, distance_cm, epsilon, offset=0.0):
    """Synthetic mean times for a = g/(1+eps)(theta - offset), rounded to 0.01 s."""
    times = []
    for angle in angles:
        accel = 9.78 / (1 + epsilon) * (sin(radians(angle)) - offset)
        times.append(round(sqrt(2 * distance_cm / 100 / accel) + rng.choice((-0.02, 0.0, 0.02)), 2))
    return tuple(times)


def _three(rng, base):
    return tuple(round(base + rng.choice((-0.06, -0.03, 0.0, 0.03, 0.06)), 2) for _ in range(3))


def lab_variant(n, rng):
    while True:
        distance_cm = rng.choice((50.0, 60.0, 80.0))
        if n == 34:
            times = _three(rng, rng.choice((1.8, 2.2, 2.8, 3.5, 4.5)))
            params = dict(distance_cm=distance_cm, times=times)
            prompt = (
                LAB_NOTE
                + f"ลูกกลิ้งจากหยุดนิ่งเป็นระยะ s={distance_cm:g} cm จับเวลาสามครั้งได้ "
                + ", ".join(f"{t:g}" for t in times)
                + " s ใช้เวลาเฉลี่ย t̄ จงหาความเร่ง a (m/s²)"
            )
            hint = r"s=\tfrac12a\bar t^2\Rightarrow a=2s/\bar t^2"
            value = q34.solve(**params)
            mean_t = sum(times) / 3
            slips = (value / 2, value / 4, 2 * distance_cm / 100 / mean_t)
        elif n == 35:
            angles = (1.0, 2.0, 3.0, 4.0, 5.0)
            epsilon = rng.choice((1.0, 1.11, 1.2, 1.3))
            times = _rolling_times(rng, angles, distance_cm, epsilon)
            params = dict(angles_deg=angles, times=times, distance_cm=distance_cm, gravity=9.78)
            prompt = (
                LAB_NOTE
                + f"ลูกเหล็ก (ไม่มีแรงเสียดทานจากการหมุน) a=g sinθ/(ε₁+1), g=9.78 m/s² ระยะกลิ้ง s={distance_cm:g} cm "
                + f"ข้อมูล θ(องศา):t̄(s) = {_pairs(angles, times)} ใช้ a=2s/t̄² แล้วลากเส้นตรงกำลังสองน้อยสุด (มีจุดตัดแกน) ของ a กับ sinθ "
                + "จงหา ε₁ จากความชัน"
            )
            hint = r"\text{slope}=\frac{g}{\epsilon_1+1}\Rightarrow\epsilon_1=\frac{g}{\text{slope}}-1"
            value = q35.solve(**params)
            slope = 9.78 / (value + 1)
            slips = (value + 1, 1 / (value + 1), 9.78 / (slope * 100) - 1)
        elif n == 36:
            radius = rng.choice((1.0, 1.25, 1.47, 1.5, 2.0))
            spacing = rng.choice((1.0, 1.5, 2.0, 2.5))
            if spacing > 1.8 * radius:
                continue
            params = dict(radius_cm=radius, spacing_cm=spacing)
            prompt = (
                f"ทรงกลมตัน (I=2MR²/5) รัศมี R={radius:g} cm กลิ้งโดยไม่ไถลบนรางคู่ขนานห่างกัน L={spacing:g} cm "
                "ในแบบจำลอง a=g sinθ/(ε+1) โดย ε=(I/MR²)k² และ k=R/√(R²−L²/4) จงหาค่า ε ตามทฤษฎี"
            )
            hint = r"\epsilon=\frac{2}{5}k^2=\frac{2}{5}\frac{R^2}{R^2-L^2/4}"
            value = q36.solve(**params)
            k = sqrt(value / 0.4)
            slips = (0.4, 0.4 * k, value * 5 / 3)
        elif n in (37, 38):
            times = _three(rng, rng.choice((2.2, 2.6, 3.0, 3.5, 4.5)))
            if len(set(times)) == 1:
                continue
            mean_t = sum(times) / 3
            sigma = sqrt(sum((t - mean_t) ** 2 for t in times) / 2)
            if n == 37:
                params = dict(times=times)
                prompt = (
                    LAB_NOTE
                    + "จับเวลาลูกยางกลิ้งระยะเดิมสามครั้งได้ "
                    + ", ".join(f"{t:g}" for t in times)
                    + " s จงหาความคลาดเคลื่อนของเวลาเฉลี่ย Δt̄=σ/√N โดย σ เป็นส่วนเบี่ยงเบนมาตรฐานตัวอย่าง (หาร N−1) (s)"
                )
                hint = r"\sigma=\sqrt{\frac{\sum(t_i-\bar t)^2}{N-1}},\quad\Delta\bar t=\sigma/\sqrt N"
                value = q37.solve(**params)
                slips = (sigma, (max(times) - min(times)) / 2, sigma / 3)
            else:
                distance_error = rng.choice((0.2, 0.5, 1.0))
                params = dict(distance_cm=distance_cm, distance_error_cm=distance_error, times=times)
                prompt = (
                    LAB_NOTE
                    + f"ระยะกลิ้ง s={distance_cm:g}±{distance_error:g} cm จับเวลาสามครั้งได้ "
                    + ", ".join(f"{t:g}" for t in times)
                    + " s ใช้ a=2s/t̄², Δt̄=σ/√N (σ หาร N−1) และ Δa/a=Δs/s+2Δt̄/t̄ จงหา Δa (m/s²)"
                )
                hint = r"\frac{\Delta a}{a}=\frac{\Delta s}{s}+2\frac{\Delta\bar t}{\bar t}"
                value = q38.solve(**params)
                a = 2 * distance_cm / 100 / mean_t**2
                dt = sigma / sqrt(3)
                slips = (
                    a * (distance_error / distance_cm + dt / mean_t),
                    a * 2 * dt / mean_t,
                    a * (distance_error / distance_cm + 2 * sigma / mean_t),
                )
        elif n in (39, 40):
            angles = (2.0, 3.0, 4.0, 5.0, 6.0)
            epsilon = rng.choice((1.4, 1.6, 1.7, 1.9))
            ratio = rng.choice((0.006, 0.008, 0.010, 0.012))
            radius, spacing = rng.choice(((1.47, 2.5), (1.5, 2.0), (2.0, 3.0)))
            k = radius / sqrt(radius**2 - spacing**2 / 4)
            times = _rolling_times(rng, angles, distance_cm, epsilon, offset=k * ratio)
            common = (
                LAB_NOTE
                + f"ลูกยางกลิ้งบนรางห่าง L={spacing:g} cm รัศมี R={radius:g} cm ระยะ s={distance_cm:g} cm "
                + "มุมเล็กใช้ a≈g/(ε₂+1)·θ − g k/(ε₂+1)·(d/R), k=R/√(R²−L²/4), g=9.78 m/s² "
                + f"ข้อมูล θ(องศา):t̄(s) = {_pairs(angles, times)} ใช้ a=2s/t̄² และ θ เป็นเรเดียน "
                + "ลากเส้นตรงกำลังสองน้อยสุดของ a กับ θ "
            )
            if n == 39:
                params = dict(angles_deg=angles, times=times, distance_cm=distance_cm, gravity=9.78)
                prompt = common + "จงหา ε₂ จากความชัน"
                hint = r"\epsilon_2=\frac{g}{\text{slope}}-1"
                value = q39.solve(**params)
                slope = 9.78 / (value + 1)
                origin = sum(radians(x) * 2 * distance_cm / 100 / t**2 for x, t in zip(angles, times)) / sum(
                    radians(x) ** 2 for x in angles
                )
                slips = (value + 1, 9.78 / (slope * pi / 180) - 1, 9.78 / origin - 1)
            else:
                params = dict(
                    angles_deg=angles,
                    times=times,
                    distance_cm=distance_cm,
                    radius_cm=radius,
                    spacing_cm=spacing,
                )
                prompt = common + "จงหา d/R จากจุดตัดแกน θ (a=0)"
                hint = r"\theta_0=k\,\frac{d}{R}\Rightarrow\frac{d}{R}=\frac{\theta_0}{k}"
                value = q40.solve(**params)
                theta0 = value * k
                slips = (theta0, theta0 * k, theta0 * 180 / pi / k)
        elif n == 41:
            best = rng.choice((3.4, 3.6, 3.8, 4.2, 4.6))
            steep = round(best * rng.choice((1.06, 1.08, 1.1)), 3)
            shallow = round(best * rng.choice((0.9, 0.92, 0.94)), 3)
            params = dict(steep=steep, shallow=shallow, gravity=9.78)
            prompt = (
                f"จากกราฟ a กับ θ ของลูกยาง เส้นชันสูงสุดที่ยังผ่านกรอบ error bar มีความชัน {steep:g} m/s² "
                f"และเส้นชันต่ำสุดมีความชัน {shallow:g} m/s² ใช้ ε₂=g/slope−1, g=9.78 m/s² "
                "จงหา Δε₂ เป็นครึ่งหนึ่งของผลต่าง ε₂ จากเส้นทั้งสอง"
            )
            hint = r"\Delta\epsilon_2=\tfrac12\left(\frac{g}{s_{min}}-\frac{g}{s_{max}}\right)"
            value = q41.solve(**params)
            slips = (2 * value, (steep - shallow) / 2, value / (9.78 / best - 1))
        elif n == 42:
            gap = rng.choice((2.0, 3.0, 3.5, 5.0, 8.0))
            length = rng.choice((30.0, 40.0, 50.0, 60.0))
            params = dict(gap_cm=gap, length_cm=length)
            prompt = (
                f"รางสองเส้นบรรจบกันที่ปลายหนึ่ง ติดสติกเกอร์บนรางทั้งสองที่ระยะ ℓ={length:g} cm จากจุดบรรจบ "
                f"วัดระยะห่างระหว่างสติกเกอร์ได้ Δy={gap:g} cm จงหามุม β ระหว่างราง (องศา)"
            )
            hint = r"\sin\frac{\beta}{2}=\frac{\Delta y}{2\ell}"
            value = q42.solve(**params)
            slips = (value / 2, radians(value), 2 * value)
        elif n == 43:
            angles = (1.0, 2.0, 3.0, 4.0, 5.0)
            c_true = rng.choice((0.65, 0.68, 0.71))
            radius = rng.choice((1.0, 1.25, 1.5))
            low, high = [], []
            for angle in angles:
                x = c_true * radius / tan(radians(angle))
                spread = x * rng.choice((0.02, 0.04, 0.06))
                low.append(round(x - spread, 1))
                high.append(round(x + spread, 1))
            params = dict(angles_deg=angles, low_cm=tuple(low), high_cm=tuple(high), radius_cm=radius)
            rows = "; ".join(f"{a:g}:{lo:g}–{hi:g}" for a, lo, hi in zip(angles, low, high))
            prompt = (
                LAB_NOTE
                + f"รางไม่ขนาน β=2θ ลูกเหล็กรัศมี R={radius:g} cm ตำแหน่งสมดุลไม่เสถียรเป็นไปตาม (x_cm/R)tanθ=C "
                + f"ข้อมูล θ(องศา):ช่วง ℓ_cm(cm) = {rows} ใช้ x_cm≈ค่าเฉลี่ยของขอบช่วง "
                + "ลากเส้นตรงกำลังสองน้อยสุดของ x_cm กับ 1/tanθ จงหา C จากความชัน"
            )
            hint = r"x_{cm}=CR\cdot\frac{1}{\tan\theta}\Rightarrow C=\text{slope}/R"
            value = q43.solve(**params)
            slope = value * radius
            only_low = q43.solve(angles_deg=angles, low_cm=tuple(low), high_cm=tuple(low), radius_cm=radius)
            slips = (slope, slope / (2 * radius), only_low)
        else:
            angle = rng.choice((1.0, 1.5, 2.0, 3.0, 4.0, 5.0))
            radius = rng.choice((1.0, 1.25, 1.5))
            params = dict(angle_deg=angle, radius_cm=radius)
            prompt = (
                f"รางสองเส้นบรรจบกันที่จุดกำเนิด ทำมุม θ={angle:g}° กับระนาบราบ และกางเป็นมุม β=2θ "
                f"ลูกเหล็กรัศมี R={radius:g} cm มีจุดสมดุลไม่เสถียรที่ (x_cm/R)tanθ=1/√2 "
                "จงหา x_cm ระยะตามแนวระดับจากจุดบรรจบ (cm)"
            )
            hint = r"x_{cm}=\frac{R}{\sqrt2\,\tan\theta}"
            value = q44.solve(**params)
            base = radius / tan(radians(angle))
            slips = (base, sqrt(2) * base, base / 2)
        answer = LAB_SOLVERS[n - 34].solve(**params)
        choices = [zpinch_number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.rolling2567_q{n}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


def lab_type(n, title):
    return question_type(
        f"phys.tpho2567_q{n:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=LAB_TOPIC,
    )


LAB_TITLES = {
    34: "ความเร่งจากการจับเวลากลิ้งลงราง",
    35: "ค่า ε₁ จากกราฟความเร่งกับ sinθ",
    36: "ค่า ε ตามทฤษฎีของทรงกลมบนรางคู่",
    37: "ความคลาดเคลื่อนของเวลาเฉลี่ย",
    38: "ความคลาดเคลื่อนของความเร่งจากการจับเวลา",
    39: "ค่า ε₂ ของลูกยางจากกราฟความเร่งกับมุม",
    40: "อัตราส่วน d/R จากจุดตัดแกนมุม",
    41: "ความคลาดเคลื่อนของ ε₂ จากเส้นชันสูงสุดต่ำสุด",
    42: "มุมระหว่างรางจากระยะห่างสติกเกอร์",
    43: "ค่าคงตัว C จากกราฟตำแหน่งสมดุลไม่เสถียร",
    44: "ตำแหน่งสมดุลไม่เสถียรบนรางไม่ขนาน",
}


@lab_type(34, LAB_TITLES[34])
class RollingPart34(PistonSheet):
    def expr(self, rng):
        return lab_variant(34, rng)


@lab_type(35, LAB_TITLES[35])
class RollingPart35(PistonSheet):
    def expr(self, rng):
        return lab_variant(35, rng)


@lab_type(36, LAB_TITLES[36])
class RollingPart36(PistonSheet):
    def expr(self, rng):
        return lab_variant(36, rng)


@lab_type(37, LAB_TITLES[37])
class RollingPart37(PistonSheet):
    def expr(self, rng):
        return lab_variant(37, rng)


@lab_type(38, LAB_TITLES[38])
class RollingPart38(PistonSheet):
    def expr(self, rng):
        return lab_variant(38, rng)


@lab_type(39, LAB_TITLES[39])
class RollingPart39(PistonSheet):
    def expr(self, rng):
        return lab_variant(39, rng)


@lab_type(40, LAB_TITLES[40])
class RollingPart40(PistonSheet):
    def expr(self, rng):
        return lab_variant(40, rng)


@lab_type(41, LAB_TITLES[41])
class RollingPart41(PistonSheet):
    def expr(self, rng):
        return lab_variant(41, rng)


@lab_type(42, LAB_TITLES[42])
class RollingPart42(PistonSheet):
    def expr(self, rng):
        return lab_variant(42, rng)


@lab_type(43, LAB_TITLES[43])
class RollingPart43(PistonSheet):
    def expr(self, rng):
        return lab_variant(43, rng)


@lab_type(44, LAB_TITLES[44])
class RollingPart44(PistonSheet):
    def expr(self, rng):
        return lab_variant(44, rng)
