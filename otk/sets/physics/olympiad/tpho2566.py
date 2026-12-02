"""Numerical variants of TPhO 22, theory problem 1 (contact mechanics)."""

from math import floor, log10, pi, sqrt

from otk.core.mistakes import named
from otk.core.registry import question_type
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sheets.tpho2566_physics import q01, q02, q03, q04, q05, q06, q07, q08, q09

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
