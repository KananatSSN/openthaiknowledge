"""Reviewed TPhO 22 theory and laboratory variants; laboratory draws use synthetic readings."""

from math import cos, floor, log10, pi, sqrt

from otk.core.mistakes import named
from otk.core.registry import question_type
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sheets.tpho2566_physics import q01, q02, q03, q04, q05, q06, q07, q08, q09

from otk.sheets.tpho2566_physics import q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20, q21

from otk.sheets.tpho2566_physics import (
    q22,
    q23,
    q24,
    q25,
    q26,
    q27,
    q28,
    q29,
    q30,
    q31,
    q32,
    q33,
    q34,
)

from otk.sheets.tpho2566_physics import (
    q35,
    q36,
    q37,
    q38,
    q39,
    q40,
    q41,
    q42,
    q43,
    q44,
    q45,
    q46,
    q47,
    q48,
)

SOLVERS = (q01, q02, q03, q04, q05, q06, q07, q08, q09)
TOPIC = "กลศาสตร์การสัมผัส"
TITLES = (
    "รัศมีผิวสัมผัส",
    "แรงตั้งฉากจากความดัน",
    "พลังงานยืดหยุ่นของผิวสัมผัส",
    "ระยะยุบมากสุดในการชน",
    "เวลาสัมผัสกำแพง",
    "ความดันสูงสุดขณะชน",
    "รัศมียังผลของล้อ",
    "แรงรองรับส่วนหน้าของล้อ",
    "สัมประสิทธิ์ความต้านทานการกลิ้ง",
)


def scientific(value, places=2):
    exponent = floor(log10(abs(value)))
    mantissa = round(value / 10**exponent, places)
    if mantissa >= 10:
        mantissa, exponent = mantissa / 10, exponent + 1
    return rf"{mantissa:.{places}f}\times10^{{{exponent}}}"


def variant(number, rng):
    radius = rng.choice((0.1, 0.2, 0.3, 0.4))
    depth = radius * rng.choice((0.002, 0.004, 0.006, 0.008))
    modulus = rng.choice((1e6, 2e6, 5e6, 8e6))
    speed = rng.choice((1.0, 2.0, 3.0, 4.0))
    sound = rng.choice((800.0, 1000.0, 1200.0, 1600.0))
    eta = rng.choice((0.2, 0.4, 0.6, 0.8))
    weight = rng.choice((400.0, 600.0, 800.0, 1000.0))
    offset = radius * rng.choice((0.01, 0.02, 0.03, 0.04))
    sphere = f"ทรงกลมยืดหยุ่นรัศมี R={radius:g} m ยุบ h={depth:g} m โดย h≪R"
    material = f" E={modulus:g} Pa เป็นยังก์มอดูลัสยังผล"
    collision = f"ทรงกลมยืดหยุ่นเนื้อเดียวรัศมี R={radius:g} m ชนกำแพงแข็งตั้งฉากด้วย u={speed:g} m/s อัตราเร็วเสียง c={sound:g} m/s โดย c²=E/ρ ไม่มีแรงโน้มถ่วง"
    wheel = f"แบบจำลองล้อรัศมี R={radius:g} m ยุบ h={depth:g} m โดย h≪R"
    if number == 1:
        params = dict(radius=radius, depth=depth)
        prompt = sphere + " ผิวโค้งคงรัศมี R จงหารัศมี a ของผิวสัมผัสวงกลมตามการประมาณอันดับนำ (m)"
        hint = r"a^2=R^2-(R-h)^2\approx2Rh"
        slips = (sqrt(radius * depth), 2 * sqrt(2 * radius * depth), depth)
    elif number == 2:
        params = dict(modulus=modulus, radius=radius, depth=depth)
        prompt = (
            sphere
            + material
            + " มี a=√(2Rh) และ p(r)=√2 Eh/(πa) √(1−r²/a²) จงอินทิเกรตหาแรงตั้งฉากรวม (N)"
        )
        hint = r"F=\int_0^a p(r)2\pi r\,dr"
        force = q02.solve(**params)
        slips = (force * 1.5, force * 0.5, force * 3)
    elif number == 3:
        params = dict(modulus=modulus, radius=radius, depth=depth)
        prompt = (
            sphere + material + " แรงคืนรูปขนาด F(h)=4E√R h^(3/2)/3 กำหนด U(0)=0 จงหาพลังงานยืดหยุ่น (J)"
        )
        hint = r"U(h)=\int_0^h F(x)\,dx"
        energy = q03.solve(**params)
        slips = (energy * 2.5, energy * 1.25, energy * 0.5)
    elif number == 4:
        params = dict(radius=radius, speed=speed, sound=sound)
        prompt = collision + " ใช้ U(h)=8E√R h^(5/2)/15 และ m=4πρR³/3 จงหาระยะยุบมากสุด (m)"
        hint = r"U(h_{\max})=\frac12mu^2"
        h = q04.solve(**params)
        slips = (
            h * 2**0.4,
            h / (5 * pi / 4) ** 0.4,
            radius * (5 * pi / 4) ** 0.4 * (speed / sound) ** 0.4,
        )
    elif number == 5:
        params = dict(depth=depth, speed=speed)
        prompt = f"ทรงกลมชนกำแพงยืดหยุ่นด้วย u={speed:g} m/s ยุบมากสุด hₘ={depth:g} m อัตราเร็วยุบ v=u√(1−(h/hₘ)^(5/2)) ใช้ ∫₀¹(1−x^(5/2))^(−1/2)dx≈1.47 จงหาเวลาสัมผัสทั้งหมด (s)"
        hint = r"T=2\int_0^{h_m}\frac{dh}{v(h)}"
        slips = (1.47 * depth / speed, 2 * depth / speed, 4 * 1.47 * depth / speed)
    elif number == 6:
        params = dict(modulus=modulus, speed=speed, sound=sound)
        prompt = (
            collision
            + material
            + " ที่ระยะยุบ h มี a=√(2Rh), p(r)=√2 Eh/(πa) √(1−r²/a²), U=8E√R h^(5/2)/15 จงหาความดันสูงสุดระหว่างชน (Pa)"
        )
        hint = r"p_{\max}=p(0,h_{\max}),\quad U(h_{\max})=\frac12mu^2"
        pressure = q06.solve(**params)
        slips = (pressure * 2 / 3, pressure * pi, pressure * sqrt(2))
    elif number == 7:
        params = dict(radius=radius, depth=depth)
        prompt = (
            wheel
            + " ผิวสัมผัสไม่ไถล มีมุมครึ่งผิวสัมผัส θ โดย cosθ=1−h/R และ V/ω=R sinθ/θ จงหา Rₑ=V/ω ถึงอันดับหนึ่งใน h/R (m)"
        )
        hint = (
            r"\frac{\sin\theta}{\theta}\approx1-\frac{\theta^2}{6},\quad\theta^2\approx\frac{2h}{R}"
        )
        slips = (radius - depth, radius + depth / 3, radius)
    elif number == 8:
        params = dict(weight=weight, eta=eta)
        prompt = f"ล้อมีน้ำหนัก W={weight:g} N แรงตั้งฉากส่วนหน้า N₁ และส่วนหลัง N₂ โดย N₂=(1−η)N₁, η={eta:g} ล้อไม่เร่งในแนวดิ่ง จงหา N₁ (N)"
        hint = r"N_1+N_2=W"
        slips = (weight / 2, weight * (1 - eta) / (2 - eta), weight / (1 + eta))
    else:
        params = dict(radius=radius, depth=depth, offset=offset, eta=eta)
        prompt = (
            wheel
            + f" มีแรงรองรับหน้า N₁ และหลัง N₂=(1−η)N₁, η={eta:g} กระทำห่างแนวดิ่งผ่านศูนย์กลางข้างละ e={offset:g} m มีแรงดึงแนวระดับผ่านศูนย์กลางให้กลิ้งด้วยความเร็วคงที่ แรงต้าน f ที่พื้นชี้ย้อนการเคลื่อนที่ จงหา f/W"
        )
        hint = r"(N_1-N_2)e=f(R-h),\quad N_1+N_2=W"
        slips = (
            eta * offset / (radius - depth),
            offset / ((2 - eta) * (radius - depth)),
            eta * offset / ((2 - eta) * (radius + depth)),
        )
    answer = SOLVERS[number - 1].solve(**params)
    choices = [scientific(v, 4 if number == 7 else 2) for v in (answer, *slips)]
    if len(set(choices)) != 4:
        return variant(number, rng)
    return MathDraw(
        "",
        choices[0],
        prompt=prompt + f" (ตอบเลขนัยสำคัญ {5 if number == 7 else 3} ตัว)",
        hint=hint,
        distractors=[
            named(f"phys.contact_q{number:02}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
        ],
    )


class ContactSheet(WordProblem):
    sheet_id = "tpho2566_physics"
    sheet = "ฟิสิกส์โอลิมปิกระดับชาติ ครั้งที่ 22 (2566)"


def register(number):
    return question_type(
        f"phys.tpho2566_q{number:02}",
        display_name={"th": TITLES[number - 1]},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=TOPIC,
    )


@register(1)
class ContactRadius(ContactSheet):
    def expr(self, rng):
        return variant(1, rng)


@register(2)
class ContactForce(ContactSheet):
    def expr(self, rng):
        return variant(2, rng)


@register(3)
class ContactEnergy(ContactSheet):
    def expr(self, rng):
        return variant(3, rng)


@register(4)
class MaximumIndentation(ContactSheet):
    def expr(self, rng):
        return variant(4, rng)


@register(5)
class ContactDuration(ContactSheet):
    def expr(self, rng):
        return variant(5, rng)


@register(6)
class PeakPressure(ContactSheet):
    def expr(self, rng):
        return variant(6, rng)


@register(7)
class EffectiveRadius(ContactSheet):
    def expr(self, rng):
        return variant(7, rng)


@register(8)
class FrontNormalForce(ContactSheet):
    def expr(self, rng):
        return variant(8, rng)


@register(9)
class RollingResistance(ContactSheet):
    def expr(self, rng):
        return variant(9, rng)


FARADAY_TOPIC = "ปรากฏการณ์ฟาราเดย์"
FARADAY_SOLVERS = (q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20, q21)


def optical_number(value, places=2):
    """Uniform significant figures, including signed answers."""
    exponent = floor(log10(abs(value)))
    mantissa = round(value / 10**exponent, places)
    if abs(mantissa) >= 10:
        mantissa, exponent = mantissa / 10, exponent + 1
    return rf"{mantissa:.{places}f}\times10^{{{exponent}}}"


def faraday_variant(number, rng):
    while True:
        if number in (10, 14):
            amplitude = rng.choice((2.0, 3.0, 4.0, 6.0, 8.0))
            twelfths = rng.choice((1, 2, 4, 5, 7, 8, 10, 11))
            fraction = twelfths / 12
            params = dict(amplitude=amplitude, fraction=fraction)
            sign = "+" if number == 10 else "−"
            prompt = f"คลื่นเดินทางตาม +z มี Ex=E₀cos(kz−ωt), Ey={sign}E₀sin(kz−ωt), E₀={amplitude:g} V/m ที่ z=0 และ t/T={twelfths}/12 จงหา Ey แบบมีเครื่องหมาย (V/m)"
            hint = r"\omega t=2\pi t/T,\quad kz-\omega t=-2\pi t/T"
            y = FARADAY_SOLVERS[number - 10].solve(**params)
            slips = (-y, amplitude * cos(2 * pi * fraction), amplitude)
        elif number == 11:
            ratio = rng.choice((2.0, 3.0, 4.0))
            natural = rng.choice((2.0, 3.0, 4.0))
            x = rng.choice((0.1, 0.2, 0.3))
            field = rng.choice((2.0, 3.0, 4.0))
            magnetic = rng.choice((0.2, 0.4, 0.6))
            vy = rng.choice((-2.0, -1.0, 1.0, 2.0))
            damping = rng.choice((0.2, 0.4, 0.6))
            vx = rng.choice((1.0, 2.0, 3.0))
            params = dict(
                ratio=ratio,
                natural=natural,
                x=x,
                field=field,
                magnetic=magnetic,
                vy=vy,
                damping=damping,
                vx=vx,
            )
            prompt = f"แบบจำลองพาหะประจุ −e มวลยังผล m มี e/m={ratio:g} C/kg, ω₀={natural:g} rad/s, x={x:g} m, Ex={field:g} V/m, Bz={magnetic:g} T, vy={vy:g} m/s, vx={vx:g} m/s และ b/m={damping:g} s⁻¹ แรงคืนรูปคือ −mω₀²r แรงต้านคือ −bv จงหา ax (m/s²)"
            hint = (
                r"m\mathbf a=-m\omega_0^2\mathbf r-e(\mathbf E+\mathbf v\times\mathbf B)-b\mathbf v"
            )
            slips = (
                -(natural**2) * x + ratio * (field + magnetic * vy) - damping * vx,
                -(natural**2) * x - ratio * (field - magnetic * vy) - damping * vx,
                -(natural**2) * x - ratio * (field + magnetic * vy) + damping * vx,
            )
        elif number == 12:
            ratio = rng.choice((1.6e11, 1.7e11, 1.8e11, 2e11))
            magnetic = rng.choice((-0.004, -0.002, 0.001, 0.003, 0.005))
            params = dict(ratio=ratio, magnetic=magnetic)
            prompt = f"แบบจำลองพาหะประจุ −e มวลยังผล m กำหนดพารามิเตอร์แบบมีเครื่องหมาย Ωc=−eB₀/m โดย e/m={ratio:g} C/kg และ B₀={magnetic:g} T จงหา Ωc (rad/s)"
            hint = r"\Omega_c=-\frac{e}{m}B_0"
            value = -ratio * magnetic
            slips = (-value, value * 2 * pi, value / (2 * pi))
        elif number in (13, 15):
            strength = rng.choice((2e20, 4e20, 6e20, 8e20))
            detuning = rng.choice((1e21, 1.2e21, 1.6e21, 2e21))
            magnetic = rng.choice((1e20, 2e20, 3e20, 4e20))
            params = dict(strength=strength, detuning=detuning, magnetic=magnetic)
            mode = "L" if number == 13 else "R"
            denominator = "Δ−b" if number == 13 else "Δ+b"
            prompt = f"ตัวกลางไม่เป็นแม่เหล็กมี A=Ne²/(mε₀)={strength:g} s⁻², Δ=ω₀²−ω²={detuning:g} s⁻², b=eB₀ω/m={magnetic:g} s⁻² โหมด {mode} มีแอมพลิจูดการกระจัด x₀=−eE₀/[m({denominator})] ใช้ P₀=−Nex₀ และ n²=1+P₀/(ε₀E₀) จงหา n{mode}"
            hint = r"n^2-1=-\frac{Nex_0}{\epsilon_0 E_0}"
            denom = detuning - magnetic if number == 13 else detuning + magnetic
            other = detuning + magnetic if number == 13 else detuning - magnetic
            slips = (1 + strength / denom, sqrt(1 + strength / other), sqrt(strength / denom))
        elif number == 16:
            amplitude = rng.choice((2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0))
            params = dict(amplitude=amplitude)
            prompt = f"แสงเชิงเส้นมี Ex={amplitude:g}cosψ V/m และ Ey=0 แยกเป็นสองคลื่นวงกลม Ex,L=C cosψ, Ey,L=C sinψ และ Ex,R=C cosψ, Ey,R=−C sinψ จงหาแอมพลิจูด C ของแต่ละโหมด (V/m)"
            hint = r"E_{x,L}+E_{x,R}=E_x,\quad E_{y,L}+E_{y,R}=0"
            slips = (amplitude, amplitude / sqrt(2), amplitude / 4)
        elif number in (17, 18):
            left = rng.choice((1.44, 1.46, 1.48, 1.52, 1.54, 1.56))
            right = 1.5
            wavelength = rng.choice((400e-9, 500e-9, 600e-9, 700e-9))
            common = f"แสงเดินทางตาม +z มีโหมด L เป็น (cosψL,sinψL) และ R เป็น (cosψR,−sinψR) ในระนาบ xy แอมพลิจูดเท่ากัน โดย ψj=njkz−ωt, nL={left:g}, nR={right:g}, λ={wavelength:g} m ในสุญญากาศ และ k=2π/λ "
            if number == 17:
                length = rng.choice((1e-7, 2e-7, 3e-7, 4e-7))
                params = dict(left=left, right=right, length=length, wavelength=wavelength)
                prompt = (
                    common
                    + f"ที่ z=0 แสงเชิงเส้นอยู่แนว x หลังผ่านระยะ ℓ={length:g} m จงหามุมหมุน φ (rad) โดย +x ไป +y เป็นบวก"
                )
                hint = r"\phi=\frac{(k_L-k_R)\ell}{2}"
                value = pi * (left - right) * length / wavelength
                slips = (-value, 2 * value, value * 180 / pi)
            else:
                params = dict(left=left, right=right, wavelength=wavelength)
                prompt = common + "เขียนคลื่นรวมเป็น E₀(cosΦ,sinΦ)cos(kTz−ωt) จงหา kT (rad/m)"
                hint = r"\cos A+\cos B=2\cos\frac{A+B}{2}\cos\frac{A-B}{2}"
                value = pi * (left + right) / wavelength
                slips = (2 * value, pi * (left - right) / wavelength, 2 * pi / wavelength)
        elif number == 19:
            ratio = rng.choice((1.6e11, 1.7e11, 1.8e11, 2e11))
            light = 3e8
            params = dict(ratio=ratio, light=light)
            prompt = f"แบบจำลองฟาราเดย์ของพาหะประจุ −e มวลยังผล m ในสนามอ่อนให้ nL−nR≈(eB/m)(n₀²−1)ω/[n₀(ω₀²−ω²)] และ φ=π(nL−nR)ℓ/λ เมื่อ λ=2πc/ω, e/m={ratio:g} C/kg, c={light:g} m/s จงหา V₀ ใน V=V₀[(n₀²−1)/n₀][ω²/(ω₀²−ω²)] โดย V=φ/(ℓB) (rad m⁻¹ T⁻¹)"
            hint = r"\frac{\pi}{\lambda}=\frac{\omega}{2c}"
            value = ratio / (2 * light)
            slips = (2 * value, value / (2 * pi), value * 2 * pi)
        elif number == 20:
            wavelength = rng.choice((450.0, 480.0, 510.0, 550.0, 600.0, 650.0))
            anomaly = rng.choice((0.774, 0.788, 0.8, 0.82))
            params = dict(
                wavelength=wavelength,
                anomaly=anomaly,
                ratio=1.75882e11,
                light=3e8,
                resonance=1.950e16,
            )
            prompt = f"แก้วมี n₀²=1+1.265λ²/(λ²−96.65²) โดย λ={wavelength:g} nm และให้ตัวคูณ γ={anomaly:g} ใช้ V=γ[e/(2mc)][(n₀²−1)/n₀][ω²/(ω₀²−ω²)], ω=2πc/λ, ω₀=1.950×10¹⁶ rad/s, e/m=1.75882×10¹¹ C/kg, c=3.00×10⁸ m/s จงหา V (rad m⁻¹ T⁻¹)"
            hint = r"\lambda_{\rm SI}=10^{-9}\lambda_{\rm nm}"
            value = q20.solve(**params)
            n = sqrt(1 + 1.265 * wavelength * wavelength / (wavelength * wavelength - 96.65**2))
            slips = (value / anomaly, value * n, value * 2)
        else:
            verdet = rng.choice((5.0, 7.415, 10.0, 12.0, 15.0))
            length = rng.choice((0.05, 0.1, 0.15, 0.2))
            magnetic = rng.choice((-0.01, -0.005, 0.002, 0.005, 0.01))
            params = dict(verdet=verdet, length=length, magnetic=magnetic)
            prompt = f"ตัวกลางมีค่าคงที่เวอร์เดต์ V={verdet:g} rad m⁻¹ T⁻¹ ยาว ℓ={length:g} m อยู่ในสนาม B={magnetic:g} T ตามแกน +z แบบมีเครื่องหมาย กำหนด φ=VℓB เป็นบวกจาก +x ไป +y จงหา φ ในหน่วยองศา"
            hint = r"\phi_{\rm deg}=V\ell B\frac{180}{\pi}"
            value = verdet * length * magnetic * 180 / pi
            slips = (value * pi / 180, -value, value * 2)
        answer = FARADAY_SOLVERS[number - 10].solve(**params)
        if not answer or any(not v for v in slips):
            continue
        places = 4 if number in (13, 15) else 2
        choices = [optical_number(v, places) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + f" (ตอบเลขนัยสำคัญ {places + 1} ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.faraday_q{number:02}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


class FaradaySheet(ContactSheet):
    pass


def faraday_type(number, title):
    return question_type(
        f"phys.tpho2566_q{number:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=FARADAY_TOPIC,
    )


@faraday_type(10, "องค์ประกอบสนามของโพลาไรซ์วงกลมซ้าย")
class FaradayPart10(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(10, rng)


@faraday_type(11, "ความเร่งของอิเล็กตรอนในไดอิเล็กทริก")
class FaradayPart11(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(11, rng)


@faraday_type(12, "พารามิเตอร์ไซโคลตรอนแบบมีเครื่องหมาย")
class FaradayPart12(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(12, rng)


@faraday_type(13, "ดัชนีหักเหของโหมดวงกลมซ้าย")
class FaradayPart13(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(13, rng)


@faraday_type(14, "องค์ประกอบสนามของโพลาไรซ์วงกลมขวา")
class FaradayPart14(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(14, rng)


@faraday_type(15, "ดัชนีหักเหของโหมดวงกลมขวา")
class FaradayPart15(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(15, rng)


@faraday_type(16, "แยกแสงเชิงเส้นเป็นโหมดวงกลม")
class FaradayPart16(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(16, rng)


@faraday_type(17, "มุมฟาราเดย์จากดัชนีสองโหมด")
class FaradayPart17(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(17, rng)


@faraday_type(18, "เลขคลื่นพาหะของแสงรวม")
class FaradayPart18(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(18, rng)


@faraday_type(19, "ตัวคูณคงที่ในค่าคงที่เวอร์เดต์")
class FaradayPart19(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(19, rng)


@faraday_type(20, "ค่าคงที่เวอร์เดต์ของแก้ว")
class FaradayPart20(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(20, rng)


@faraday_type(21, "มุมหมุนจากค่าคงที่เวอร์เดต์")
class FaradayPart21(FaradaySheet):
    def expr(self, rng):
        return faraday_variant(21, rng)


QUANTUM_TOPIC = "ความจุควอนตัม"
QUANTUM_SOLVERS = (q22, q23, q24, q25, q26, q27, q28, q29, q30, q31, q32, q33, q34)


def quantum_variant(number, rng):
    while True:
        relative = rng.choice((2.0, 3.9, 5.0, 8.0))
        depth = rng.choice((100e-9, 200e-9, 300e-9, 500e-9))
        voltage = rng.choice((0.004, 0.008, 0.01, 0.02, 0.04))
        length = rng.choice((1e-9, 2e-9, 3e-9, 5e-9))
        count = rng.randint(4, 15)
        mode = rng.randint(1, 6)
        density = rng.choice((1e12, 2e12, 5e12, 8e12))
        velocity = 1.15e6
        capacitor = f"ตัวเก็บประจุแผ่นขนานละเลยขอบ มี εr={relative:g}, d={depth:g} m "
        constants = "ใช้ e=1.602×10⁻¹⁹ C, ε₀=8.854×10⁻¹² F/m "
        quantum_constants = "ใช้ h=6.626×10⁻³⁴ J s, m=9.11×10⁻³¹ kg "
        graphene_constants = "ใช้ ℏ=1.055×10⁻³⁴ J s, vF=1.15×10⁶ m/s "
        if number == 22:
            params = dict(voltage=voltage, relative=relative, depth=depth)
            prompt = (
                capacitor
                + f"ต่อ V={voltage:g} V แผ่นบนรับอิเล็กตรอนเพิ่ม จำนวนอิเล็กตรอนที่เพิ่มต่อพื้นที่ n เป็นเท่าใด (m⁻²) ใช้แบบจำลองโลหะคลาสสิก "
                + constants
            )
            hint = r"ne=\epsilon_r\epsilon_0 V/d"
            value = q22.solve(**params)
            slips = (value * relative, value / relative, value * 2)
        elif number == 23:
            params = dict(relative=relative, depth=depth)
            prompt = capacitor + "จงหาความจุเรขาคณิตต่อพื้นที่ CG (F/m²) " + constants
            hint = r"C_G=\epsilon_r\epsilon_0/d"
            value = q23.solve(**params)
            slips = (value / relative, value * relative, value / 2)
        elif number == 24:
            params = dict(length=length, mode=mode)
            prompt = f"อนุภาคในกล่องหนึ่งมิติยาว a={length:g} m เป็นคลื่นนิ่งที่ปลายทั้งสองเป็นบัพ จงหาความยาวคลื่นของโหมด j={mode} (m) โดย j เริ่มที่ 1"
            hint = r"a=j\lambda_j/2"
            value = q24.solve(**params)
            slips = (value / 2, value * 2, length / (mode + 1))
        elif number == 25:
            params = dict(length=length, mode=mode)
            prompt = (
                f"อิเล็กตรอนในกล่องศักย์อนันต์หนึ่งมิติยาว a={length:g} m อยู่โหมด j={mode} มี λj=2a/j และ p=h/λj จงหาพลังงานจลน์ (J) "
                + quantum_constants
            )
            hint = r"E_j=p_j^2/(2m)"
            value = q25.solve(**params)
            slips = (value * 2, value / 4, value * mode)
        elif number == 26:
            params = dict(count=count)
            prompt = f"ที่ T=0 K มีอิเล็กตรอน N={count} ตัวในกล่องหนึ่งมิติ แต่ละระดับ j=1,2,… รับได้สองตัวต่างสปิน พลังงานเพิ่มตาม j จงหาระดับ j สูงสุดที่ถูกครอบครอง"
            hint = r"j_F=\lceil N/2\rceil"
            value = q26.solve(**params)
            slips = (count, 2 * count, value - 1)
        elif number == 27:
            params = dict(length=length, count=count)
            prompt = (
                f"ที่ T=0 K มีอิเล็กตรอน N={count} ตัวในกล่องศักย์อนันต์หนึ่งมิติยาว a={length:g} m แต่ละระดับรับได้สองสปิน จงหาพลังงานสูงสุดที่ถูกครอบครอง (J) "
                + quantum_constants
            )
            hint = r"E_F=\frac{h^2}{8ma^2}\lceil N/2\rceil^2"
            value = q27.solve(**params)
            base = 6.626e-34**2 / (8 * 9.11e-31 * length**2)
            slips = (
                base * count**2,
                base * ((count + 1) // 2),
                base * (((count + 1) // 2) + 1) ** 2,
            )
        elif number == 28:
            temperature = rng.choice((100.0, 200.0, 300.0, 400.0, 600.0))
            params = dict(temperature=temperature)
            prompt = (
                f"อิเล็กตรอนในกล่องหนึ่งมิติมี Ej=h²j²/(8ma²), j≥1 ที่ T={temperature:g} K ต้องการให้ทุกช่องว่างระดับติดกันมากกว่า kBT จงหาขีดแบ่ง acrit ที่ช่องว่างต่ำสุดเท่ากับ kBT โดยเงื่อนไขแยกระดับคือ a<acrit (m) "
                + quantum_constants
                + "และ kB=1.38×10⁻²³ J/K"
            )
            hint = r"E_2-E_1=3h^2/(8ma^2)"
            value = q28.solve(**params)
            slips = (value / sqrt(3), value * sqrt(3), value * sqrt(2))
        elif number == 29:
            potential = rng.choice((-0.02, -0.01, -0.005, 0.005, 0.01, 0.02))
            params = dict(potential=potential)
            prompt = f"แบบจำลองโลหะกำหนดพลังงานจลน์อ้างอิงของอิเล็กตรอนเป็นศูนย์ ระดับในโลหะไม่เปลี่ยนเมื่อถ่ายประจุ หากเลือกศักย์ของโลหะเทียบจุดอ้างอิงเป็น φ={potential:g} V จงหาพลังงานรวมต่ออิเล็กตรอนประจุ −e (J) ใช้ e=1.602×10⁻¹⁹ C"
            hint = r"E_{\rm metal}=0+(-e)\phi"
            value = q29.solve(**params)
            slips = (-value, value / 2, value * 2)
        elif number == 30:
            params = dict(density=density, relative=relative, depth=depth)
            prompt = (
                capacitor
                + f"แผ่นกราฟีนมีความหนาแน่นอิเล็กตรอนเพิ่ม n={density:g} m⁻² แผ่นตรงข้ามต่อกราวด์ จงหาพลังงานศักย์ไฟฟ้าต่ออิเล็กตรอนในกราฟีน (J) ละเลยพลังงานปฏิสัมพันธ์ภายในแผ่น "
                + constants
            )
            hint = r"U_{\rm elec}=(-e)(-ne/C_G)"
            value = q30.solve(**params)
            slips = (-value, value / 2, value * relative)
        elif number == 31:
            params = dict(relative=relative, depth=depth, velocity=velocity)
            prompt = (
                capacitor
                + "ในแบบจำลองกราฟีนกำหนด CG=εrε₀/d สมดุลให้ e²n/CG+ℏvF√(πn)=eV เขียนคำตอบเป็น n=(√(n₀+CGV/e)−√n₀)² จงหา n₀ (m⁻²) "
                + constants
                + graphene_constants
            )
            hint = r"y=\sqrt n,\quad (e^2/C_G)y^2+\hbar v_F\sqrt\pi\,y-eV=0"
            value = q31.solve(**params)
            slips = (4 * value, value / 4, value / pi)
        elif number == 32:
            params = dict(voltage=voltage, relative=relative, depth=depth, velocity=velocity)
            prompt = (
                capacitor
                + f"กราฟีนรับอิเล็กตรอนภายใต้ V={voltage:g} V และมี EF=ℏvF√(πn) สมดุลให้ e²n/CG+EF=eV โดย CG=εrε₀/d จงหา n (m⁻²) "
                + constants
                + graphene_constants
            )
            hint = r"\text{Solve in }y=\sqrt n\ge0"
            value = q32.solve(**params)
            classical = relative * 8.854e-12 * voltage / (1.602e-19 * depth)
            slips = (classical, value * 2, value / 2)
        elif number == 33:
            params = dict(density=density, velocity=velocity)
            prompt = (
                f"กราฟีนมี n={density:g} m⁻² และ EF=ℏvF√(πn) นิยาม 1/Ctot=(1/e)dV/dn=1/CG+1/CQ จาก eV=e²n/CG+EF จงหา CQ (F/m²) "
                + constants
                + graphene_constants
            )
            hint = r"C_Q=e^2\left(\frac{dE_F}{dn}\right)^{-1}"
            value = q33.solve(**params)
            slips = (value / 2, value * 2, value * pi)
        else:
            params = dict(voltage=voltage, relative=relative, depth=depth, velocity=velocity)
            prompt = (
                capacitor
                + f"ที่ V={voltage:g} V โลหะคลาสสิกมี nm=CGV/e ส่วนกราฟีนมี e²ng/CG+ℏvF√(πng)=eV โดย CG=εrε₀/d จงหาอัตราส่วน nm/ng "
                + constants
                + graphene_constants
            )
            hint = r"n_g<n_m,\quad n_g\text{ follows the energy balance}"
            value = q34.solve(**params)
            slips = (1 / value, value**2, sqrt(value))
        answer = QUANTUM_SOLVERS[number - 22].solve(**params)
        if number == 26:
            choices = [str(v) for v in (answer, *slips)]
        else:
            choices = [optical_number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt=prompt + ("" if number == 26 else " (ตอบเลขนัยสำคัญ 3 ตัว)"),
            hint=hint,
            distractors=[
                named(f"phys.quantum_q{number:02}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


def quantum_type(number, title):
    return question_type(
        f"phys.tpho2566_q{number:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=QUANTUM_TOPIC,
    )


@quantum_type(22, "ความหนาแน่นอิเล็กตรอนแบบคลาสสิก")
class QuantumPart22(ContactSheet):
    def expr(self, rng):
        return quantum_variant(22, rng)


@quantum_type(23, "ความจุเรขาคณิตต่อพื้นที่")
class QuantumPart23(ContactSheet):
    def expr(self, rng):
        return quantum_variant(23, rng)


@quantum_type(24, "ความยาวคลื่นในกล่องหนึ่งมิติ")
class QuantumPart24(ContactSheet):
    def expr(self, rng):
        return quantum_variant(24, rng)


@quantum_type(25, "พลังงานอิเล็กตรอนในกล่อง")
class QuantumPart25(ContactSheet):
    def expr(self, rng):
        return quantum_variant(25, rng)


@quantum_type(26, "ระดับสูงสุดจากการเติมสปิน")
class QuantumPart26(ContactSheet):
    def expr(self, rng):
        return quantum_variant(26, rng)


@quantum_type(27, "พลังงานเฟอร์มีในกล่องหนึ่งมิติ")
class QuantumPart27(ContactSheet):
    def expr(self, rng):
        return quantum_variant(27, rng)


@quantum_type(28, "ขีดแบ่งการแยกระดับพลังงาน")
class QuantumPart28(ContactSheet):
    def expr(self, rng):
        return quantum_variant(28, rng)


@quantum_type(29, "พลังงานอ้างอิงของแผ่นโลหะ")
class QuantumPart29(ContactSheet):
    def expr(self, rng):
        return quantum_variant(29, rng)


@quantum_type(30, "พลังงานไฟฟ้าของอิเล็กตรอนในกราฟีน")
class QuantumPart30(ContactSheet):
    def expr(self, rng):
        return quantum_variant(30, rng)


@quantum_type(31, "พารามิเตอร์ความหนาแน่นกราฟีน")
class QuantumPart31(ContactSheet):
    def expr(self, rng):
        return quantum_variant(31, rng)


@quantum_type(32, "ความหนาแน่นกราฟีนจากสมดุลพลังงาน")
class QuantumPart32(ContactSheet):
    def expr(self, rng):
        return quantum_variant(32, rng)


@quantum_type(33, "ความจุควอนตัมต่อพื้นที่ของกราฟีน")
class QuantumPart33(ContactSheet):
    def expr(self, rng):
        return quantum_variant(33, rng)


@quantum_type(34, "เปรียบเทียบความหนาแน่นโลหะกับกราฟีน")
class QuantumPart34(ContactSheet):
    def expr(self, rng):
        return quantum_variant(34, rng)


LAB_TOPIC = "สลิงกี้และลูกตุ้มควบคู่"
LAB_SOLVERS = (q35, q36, q37, q38, q39, q40, q41, q42, q43, q44, q45, q46, q47, q48)


def lab_variant(number, rng):
    while True:
        if number == 35:
            mass = rng.choice((15.0, 18.1, 20.0, 24.0))
            coils = rng.choice((24, 28, 29, 32))
            params = dict(mass=mass, coils=coils)
            prompt = f"สลิงกี้สม่ำเสมอมีมวลรวม m={mass:g} g จำนวน N={coils} ขด จงหามวลต่อขด (g)"
            hint = r"m_1=m/N"
            value = q35.solve(**params)
            slips = (mass, mass / (coils - 1), value / 1000)
        elif number == 36:
            span = rng.choice((12.0, 16.0, 20.0, 24.0))
            uncertainty = rng.choice((0.2, 0.4, 0.5))
            coils = rng.choice((8, 10, 12))
            params = dict(span=span, uncertainty=uncertainty, coils=coils)
            prompt = f"ความหนารวมของสลิงกี้ N={coils} ขดคือ L={span:g}±{uncertainty:g} mm ถือว่าจำนวนขดไม่มีความไม่แน่นอน จงหาความไม่แน่นอนสัมบูรณ์ของความหนาต่อขด (mm)"
            hint = r"\Delta L_1=\Delta L/N"
            value = q36.solve(**params)
            slips = (uncertainty, uncertainty / sqrt(coils), 2 * value)
        elif number == 37:
            coils = (2, 6, 10, 14, 18)
            natural = rng.choice((1.2, 1.4, 1.6, 1.8))
            slope = rng.choice((0.18, 0.22, 0.26, 0.3))
            positions = tuple(
                round(n * (natural + slope * n) + rng.choice((-0.1, 0, 0.1)), 3) for n in coils
            )
            params = dict(coils=coils, positions=positions)
            data = "; ".join(f"{n}:{y:g}" for n, y in zip(coils, positions))
            prompt = f"ข้อมูลสังเคราะห์การห้อยสลิงกี้ให้ n:y_n(mm) เป็น {data} ใช้ y_n/n=L₀,₁+bn จงหา L₀,₁ จาก OLS ไม่ถ่วงน้ำหนักของ y_n/n กับ n (mm)"
            hint = r"L_{0,1}=\bar z-b\bar n,\quad z=y_n/n"
            value = q37.solve(**params)
            slips = (slope, 2 * value, value / 2)
        elif number in (38, 39):
            mass = rng.choice((0.4, 0.6, 0.62414, 0.8))
            slope = rng.choice((0.18, 0.2329, 0.28, 0.35))
            gravity = 9.78
            params = dict(mass=mass, slope=slope, gravity=gravity)
            common = f"กราฟ y_n/n กับ n ของสลิงกี้มีความชัน b={slope:g} mm และมวลต่อขด m₁={mass:g} g ใช้ b=m₁g/(2k₁), g=9.78 m/s² "
            if number == 38:
                prompt = common + "จงหา k₁ (N/m)"
                hint = r"k_1=m_1g/(2b)"
                value = q38.solve(**params)
                slips = (2 * value, value / 2, value / 1000)
            else:
                low = round(slope * 0.94, 7)
                high = round(slope * 1.04, 7)
                params.update(low=low, high=high)
                prompt = (
                    common
                    + f"ช่วงความชันคือ [{low:g},{high:g}] mm ถือว่ามวลและ g แน่นอน จงหาความไม่แน่นอนสัมบูรณ์แบบอนุรักษ์ Δk=max|k(bขอบ)−k(b)| (N/m)"
                )
                hint = r"k\propto1/b;\quad\Delta k=\max(|k_{\rm low}-k|,|k_{\rm high}-k|)"
                value = q39.solve(**params)
                slips = (value / 2, 2 * value, mass * gravity / (2 * slope))
        elif number in (40, 41):
            natural = rng.choice((1.2, 1.4, 1.55, 1.7))
            thickness = rng.choice((1.6, 1.8, 2.0))
            params = dict(natural=natural, thickness=thickness)
            if number == 40:
                prompt = f"สลิงกี้มีความยาวธรรมชาติต่อขด L₀={natural:g} mm และความหนาต่อขด LT={thickness:g} mm จงหาอัตราส่วน L₀/LT"
                hint = r"R=L_0/L_T"
                value = q40.solve(**params)
                slips = (1 / value, value * 100, value**2)
            else:
                natural_error = rng.choice((0.1, 0.15, 0.2))
                thickness_error = 0.05
                params.update(natural_error=natural_error, thickness_error=thickness_error)
                prompt = f"วัด L₀={natural:g}±{natural_error:g} mm และ LT={thickness:g}±{thickness_error:g} mm จงหาความไม่แน่นอนสัมบูรณ์อันดับหนึ่งของ R=L₀/LT โดยบวกค่าสูงสุดของแต่ละพจน์ ไม่ใช้ RSS"
                hint = r"\Delta R=\Delta L_0/L_T+L_0\Delta L_T/L_T^2"
                value = q41.solve(**params)
                slips = (value / (natural / thickness), value / 2, value * 2)
        elif number == 42:
            cycles = rng.choice((8, 10, 12))
            base = rng.choice((0.8, 0.9, 1.0, 1.1))
            times = tuple(round(cycles * base + d, 3) for d in (-0.03, 0.01, 0.02))
            params = dict(times=times, cycles=cycles)
            prompt = f"จับเวลานอร์มัลโหมดเฟสตรงข้าม N={cycles} รอบ ได้ t(s)={','.join(f'{t:g}' for t in times)} จงหา ω₂² จากค่าเฉลี่ยเวลา (s⁻²)"
            hint = r"T=\bar t/N,\quad\omega_2^2=(2\pi/T)^2"
            value = q42.solve(**params)
            slips = (value / cycles**2, value * cycles**2, value / (4 * pi * pi))
        elif number in (43, 44):
            lengths = (0.2, 0.25, 0.3, 0.4, 0.5)
            g = rng.choice((9.2, 9.6, 9.8, 10.2))
            coupling = rng.choice((12.0, 16.0, 20.0, 24.0))
            cycles = 10
            readings = tuple(
                tuple(
                    round(cycles * 2 * pi / sqrt(g / length + coupling) + noise, 4)
                    for noise in (-0.01, 0, 0.01)
                )
                for length in lengths
            )
            params = dict(lengths=lengths, readings=readings, cycles=cycles)
            data = "; ".join(
                f"{length:g}:{'/'.join(f'{t:g}' for t in row)}"
                for length, row in zip(lengths, readings)
            )
            common = f"ข้อมูลสังเคราะห์ให้ ℓ(m):เวลา {cycles} รอบสามครั้ง(s) เป็น {data} ใช้ค่าเฉลี่ยของแต่ละแถว แล้วฟิต OLS ไม่ถ่วงน้ำหนักของ ω₂² กับ 1/ℓ โดย ω₂²=g/ℓ+c, c=2k/M "
            if number == 43:
                prompt = common + "จงหา g (m/s²)"
                hint = r"g=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2}"
                value = q43.solve(**params)
                slips = (coupling, 1 / value, value / (4 * pi * pi))
            else:
                prompt = common + "จงหา c (s⁻²)"
                hint = r"c=\bar y-g\bar x"
                value = q44.solve(**params)
                slips = (g, 2 * value, value / 2)
        elif number == 45:
            lengths = (0.2, 0.25, 0.3, 0.4, 0.5)
            gravity = rng.choice((9.2, 9.6, 9.8, 10.2))
            c = rng.choice((12.0, 16.0, 20.0, 24.0))
            periods = tuple(
                round(2 * pi / (sqrt(gravity / length + c) - sqrt(gravity / length)), 5)
                for length in lengths
            )
            params = dict(lengths=lengths, periods=periods, gravity=gravity)
            data = "; ".join(f"{length:g}:{t:g}" for length, t in zip(lengths, periods))
            prompt = f"ข้อมูลสังเคราะห์ให้ ℓ(m):Tb(s) เป็น {data} โดย Tb คือเวลาที่ลูกเดิมกลับมาหยุดนิ่งอีกครั้ง ใช้ g={gravity:g} m/s² และ 2π/Tb=√(g/ℓ+c)−√(g/ℓ) จงหา c=2k/M แยกแต่ละแถวแล้วหาค่าเฉลี่ย (s⁻²)"
            hint = r"c=(2\pi/T_b)^2+(4\pi/T_b)\sqrt{g/\ell}"
            value = q45.solve(**params)
            slips = (sum((2 * pi / t) ** 2 for t in periods) / len(periods), value / 2, 2 * value)
        elif number == 46:
            total = rng.choice((24, 28, 30, 32))
            active = rng.choice((10, 14, 18, 20))
            params = dict(total=total, active=active)
            prompt = f"สลิงกี้สม่ำเสมอมี N={total} ขด ปล่อยให้ยืดได้ n={active} ขด ขดที่เหลือถูกรวบแน่นแขวนเป็นมวลปลาย ถือว่าไม่มีมวลอุปกรณ์เพิ่ม จงหา m′/m โดย m คือมวลส่วนที่ยืดได้"
            hint = r"m'/m=(N-n)/n"
            value = q46.solve(**params)
            slips = (1 / value, (total - active) / total, total / active)
        elif number == 47:
            mass_per_coil = 0.62414
            stiffness_per_coil = 13.1
            active = rng.choice((12, 16, 20, 24))
            folded = rng.choice((0, 2, 4, 8))
            cycles = 10
            beta = rng.choice((0.36, 0.38, 0.4))
            period = (
                2
                * pi
                * sqrt(
                    (folded + beta * active) * mass_per_coil * 1e-3 / (stiffness_per_coil / active)
                )
            )
            times = (round(cycles * period - 0.01, 5), round(cycles * period + 0.01, 5))
            params = dict(
                mass_per_coil=mass_per_coil,
                stiffness_per_coil=stiffness_per_coil,
                active=active,
                folded=folded,
                times=times,
                cycles=cycles,
            )
            prompt = f"ข้อมูลสังเคราะห์สลิงกี้ให้ m₁=0.62414 g, k₁=13.1 N/m ปล่อยยืด n={active} ขด รวบเป็นมวลปลาย n′={folded} ขด จับเวลา 10 รอบได้ {times[0]:g},{times[1]:g} s ใช้ k=k₁/n, m=nm₁, m′=n′m₁ และ T=2π√((m′+βm)/k) จงหา β"
            hint = r"\beta=\frac{kT^2/(4\pi^2)-m'}{m}"
            value = q47.solve(**params)
            slips = (1 / 3, value * 2, value / 2)
        else:
            ratio = rng.choice((0.0, 0.1, 0.5, 1.0, 2.0, 5.0))
            params = dict(ratio=ratio)
            prompt = f"แบบจำลองสปริงต่อเนื่องสม่ำเสมออุดมคติมี r=m′/m={ratio:g} ถ้า r>0 ให้รากพื้นฐาน 0<x<π/2 ของ rx tan x=1 และ β=1/x²−r ถ้า r=0 ให้ x=π/2 จงหา β ซึ่งนิยามจาก ω²=k/(m′+βm)"
            hint = r"\beta(0)=4/\pi^2,\quad\lim_{r\to\infty}\beta=1/3"
            value = q48.solve(**params)
            slips = (1 / 3, 0.5, 1 / value)
        answer = LAB_SOLVERS[number - 35].solve(**params)
        if any(v == 0 for v in (answer, *slips)):
            continue
        choices = [optical_number(v) for v in (answer, *slips)]
        if len(set(choices)) != 4:
            continue
        return MathDraw(
            "",
            choices[0],
            prompt="ข้อมูลสมมติสำหรับแบบฝึก: " + prompt + " (ตอบเลขนัยสำคัญ 3 ตัว)",
            hint=hint,
            distractors=[
                named(f"phys.lab2566_q{number}_slip{i}", v) for i, v in enumerate(choices[1:], 1)
            ],
        )


def lab_type(number, title):
    return question_type(
        f"phys.tpho2566_q{number:02}",
        display_name={"th": title},
        level={"th": "โอลิมปิก (สอวน.)"},
        subject="ฟิสิกส์",
        topic=LAB_TOPIC,
    )


@lab_type(35, "มวลต่อขดของสลิงกี้")
class LaboratoryPart35(ContactSheet):
    def expr(self, rng):
        return lab_variant(35, rng)


@lab_type(36, "ความไม่แน่นอนของความหนาต่อขด")
class LaboratoryPart36(ContactSheet):
    def expr(self, rng):
        return lab_variant(36, rng)


@lab_type(37, "ความยาวธรรมชาติต่อขดจากกราฟ")
class LaboratoryPart37(ContactSheet):
    def expr(self, rng):
        return lab_variant(37, rng)


@lab_type(38, "ค่าคงตัวสปริงหนึ่งขดจากความชัน")
class LaboratoryPart38(ContactSheet):
    def expr(self, rng):
        return lab_variant(38, rng)


@lab_type(39, "ความไม่แน่นอนของค่าคงตัวสปริง")
class LaboratoryPart39(ContactSheet):
    def expr(self, rng):
        return lab_variant(39, rng)


@lab_type(40, "อัตราส่วนความยาวธรรมชาติต่อความหนา")
class LaboratoryPart40(ContactSheet):
    def expr(self, rng):
        return lab_variant(40, rng)


@lab_type(41, "ความไม่แน่นอนอันดับหนึ่งของอัตราส่วน")
class LaboratoryPart41(ContactSheet):
    def expr(self, rng):
        return lab_variant(41, rng)


@lab_type(42, "ความถี่เชิงมุมกำลังสองจากการจับเวลา")
class LaboratoryPart42(ContactSheet):
    def expr(self, rng):
        return lab_variant(42, rng)


@lab_type(43, "ความเร่งโน้มถ่วงจากกราฟลูกตุ้มควบคู่")
class LaboratoryPart43(ContactSheet):
    def expr(self, rng):
        return lab_variant(43, rng)


@lab_type(44, "พจน์การควบคู่จากจุดตัดกราฟ")
class LaboratoryPart44(ContactSheet):
    def expr(self, rng):
        return lab_variant(44, rng)


@lab_type(45, "ค่าเฉลี่ยการควบคู่จากคาบถ่ายพลังงาน")
class LaboratoryPart45(ContactSheet):
    def expr(self, rng):
        return lab_variant(45, rng)


@lab_type(46, "ออกแบบอัตราส่วนมวลด้วยจำนวนขด")
class LaboratoryPart46(ContactSheet):
    def expr(self, rng):
        return lab_variant(46, rng)


@lab_type(47, "แฟกเตอร์มวลยังผลจากการสั่นแนวดิ่ง")
class LaboratoryPart47(ContactSheet):
    def expr(self, rng):
        return lab_variant(47, rng)


@lab_type(48, "แฟกเตอร์ของสปริงต่อเนื่องในแบบจำลองอุดมคติ")
class LaboratoryPart48(ContactSheet):
    def expr(self, rng):
        return lab_variant(48, rng)
