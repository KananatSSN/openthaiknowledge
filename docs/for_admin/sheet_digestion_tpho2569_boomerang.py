"""Idempotently map the reviewed TPhO 2569 boomerang wave (theory problem 3)."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-69-physics/TPhO2026_Theory_Question.pdf"
UNITS = [
    (
        "cross_plate_inertia",
        (18,),
        "โมเมนต์ความเฉื่อยของแผ่นสี่ปกรูปกากบาท",
        "แต่ละปกมวล M/4 กว้าง βℓ ยาว ℓ: I_cm=(M/4)ℓ²(β²+1)/12 บวกพจน์แกนขนาน (M/4)(ℓ/2)² แล้วรวมสี่ปกได้ I=Mℓ²(β²+4)/12",
    ),
    (
        "lift_dimensional_analysis",
        (19,),
        "หาเลขชี้กำลังของสูตรแรงยกด้วยการวิเคราะห์เชิงมิติ",
        "เทียบเลขชี้กำลังของ M, L, T ทั้งสองข้างของ dF=½Cρ^p v^q dA ([ρ]=ML⁻³, [v]=LT⁻¹, [dA]=L²) ได้ p=1, q=2",
    ),
    (
        "spinning_wing_airspeed",
        (20, 21),
        "ความเร็วอากาศตั้งฉากกับปกที่ทั้งเคลื่อนที่และหมุน",
        "บนปกที่ทำมุม θ กับแกน y แถบที่ระยะ r มี v_t=ωr+v cos θ; ที่ θ=0 ปลายปกบนเร็วสุด v+ωℓ และปลายปกล่างช้าสุด v−ωℓ (เมื่อ v>ωℓ)",
    ),
    (
        "boomerang_lift_torque",
        (22, 23, 24),
        "แรงยกลัพธ์และทอร์กลัพธ์ของบูมเมอแรงสี่ปก",
        "อินทิเกรต dF=½C_Lρv_t²βℓdr ทั้งสี่ปก: พจน์ cos/sin หักล้างกัน F=ρC_Lβℓ²(⅔ω²ℓ²+v²) ไม่ขึ้นกับ θ; ทอร์ก r×dF อยู่ในระนาบตามแนว v ขนาด τ=⅔ρC_Lβℓ⁴ωv ส่วน L=Iω ตั้งฉากกับระนาบ",
    ),
    (
        "boomerang_precession_orbit",
        (25, 26, 27),
        "การหมุนควงและรัศมีวงโคจรของบูมเมอแรง",
        "Ω=τ/(L cos φ)=8ρC_Lβℓ²v/(M(β²+4)cos φ) และ R=v/Ω=M(β²+4)cos φ/(8ρC_Lβℓ²) ไม่ขึ้นกับ v โดยตรง แต่ F sin φ=Mg ทำให้ขว้างเร็วขึ้นแล้ว φ ลดลง R จึงเพิ่มขึ้น",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/boomerang-dynamics.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="พลศาสตร์ของบูมเมอแรง", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.boomerang." + suffix
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "แบ่งปกเป็นแถบย่อยที่ระยะ r และเขียนความเร็ว แรง หรือมวลของแถบ",
                    "อินทิเกรตตามความยาวปก รวมทั้งสี่ปก แล้วใช้กับการหมุนควงหรือการโคจร",
                ],
                sources=[],
                covered_by=[],
            )
            data["units"].append(unit)
            byid[uid] = unit
        unit = byid[uid]
        for n in numbers:
            source = dict(sheet=SOURCE, item=n)
            if source not in unit["sources"]:
                unit["sources"].append(source)
            key = f"phys.tpho2569_q{n:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
