"""Reviewed TPhO 22 variants: contact mechanics and the Faraday effect."""

from math import cos, floor, log10, pi, sqrt

from otk.core.mistakes import named
from otk.core.registry import question_type
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sheets.tpho2566_physics import q01, q02, q03, q04, q05, q06, q07, q08, q09

from otk.sheets.tpho2566_physics import q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20, q21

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
