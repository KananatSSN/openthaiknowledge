"""Reviewed TPhO 23 variants: the isothermal piston and Z-pinch equilibrium."""

from math import exp, floor, log, log10, pi, sqrt
from decimal import Decimal, ROUND_HALF_UP

from otk.core.mistakes import named
from otk.core.registry import question_type
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sheets.tpho2567_physics import q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11

from otk.sheets.tpho2567_physics import q12, q13, q14, q15, q16, q17, q18, q19, q20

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
