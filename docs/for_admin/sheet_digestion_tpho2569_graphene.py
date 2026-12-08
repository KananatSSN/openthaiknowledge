"""Idempotently map the reviewed TPhO 2569 graphene wave (theory problem 2)."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-69-physics/TPhO2026_Theory_Question.pdf"
UNITS = [
    (
        "ohmic_flow",
        (9, 10, 11),
        "การไหลแบบโอห์มของอิเล็กตรอนในแผ่นสองมิติ",
        "−neE=Π_x/τ ให้ Π_x=−neEτ สม่ำเสมอทั่วความกว้างและมีทิศตรงข้ามกับ E; j_x=−(e/m)Π_x=ne²Eτ/m และ I=j_x w (ใช้มวลยังผล m)",
    ),
    (
        "viscous_channel_flow",
        (12, 13, 14),
        "การไหลแบบไฮโดรไดนามิกส์ (พอยเซย) ในช่องกว้าง w",
        "neE=ν∂²Π_x/∂y² กับ j=0 ที่ y=±w/2 ให้ j_x=ne²E(w²/4−y²)/(2νm) เป็นพาราโบลา และ I/w=ne²Ew²/(12νm) ขึ้นกับ w² ต่างจากแบบโอห์มที่ I/w คงที่",
    ),
    (
        "viscosity_from_conductance",
        (15,),
        "หาความหนืดจากความชันกราฟสภาพนำไฟฟ้ากับ w²",
        "σ=(I/w)/E=ne²w²/(12νm) กราฟ σ กับ w² มีความชัน s=ne²/(12νm) จึงได้ ν=ne²/(12ms) ระวังหน่วย (kΩ)⁻¹=10⁻³ Ω⁻¹ และ μm²=10⁻¹² m²",
    ),
    (
        "joule_heating_profile",
        (16, 17),
        "อุณหภูมิเฉลี่ยจากความร้อนจูลในแผ่นที่ขอบคงอุณหภูมิ",
        "−η T''=j·E กับ T(±w/2)=T₀: แบบโอห์มได้พาราโบลา ΔT̄=ne²E²τw²/(12ηm); แบบไฮโดรไดนามิกส์ได้พหุนามกำลังสี่ ΔT̄=ne²E²w⁴/(120νηm) จึงขึ้นกับ w⁴",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/graphene-electron-hydrodynamics.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="การไหลของอิเล็กตรอนในแกรฟีน", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.graphene_flow." + suffix
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "เขียนสมการเชิงอนุพันธ์ตามแนว y พร้อมเงื่อนไขขอบ",
                    "อินทิเกรตหาโปรไฟล์ แล้วอินทิเกรตอีกครั้งเพื่อหากระแสรวมหรือค่าเฉลี่ย",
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
