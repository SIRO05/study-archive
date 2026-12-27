# with open("raqamlar.txt", "r", encoding="utf-8") as fayl:
#     sonlar = [float(qator.strip()) for qator in fayl if qator.strip()]

# if sonlar:
#     eng_katta = max(sonlar)
#     eng_kichik = min(sonlar)
#     ortacha = sum(sonlar) / len(sonlar)
#     juft_yigindi = sum(son for son in sonlar if son % 2 == 0)

#     print(f"Eng katta son: {eng_katta}")
#     print(f"Eng kichik son: {eng_kichik}")
#     print(f"O'rtacha: {ortacha:.2f}")
#     print(f"Juft sonlar yig'indisi: {juft_yigindi}")
# else:
#     print("Faylda sonlar topilmadi.")


DARAJA_BELGILARI = str.maketrans({
    "⁰": "0",
    "¹": "1",
    "²": "2",
    "³": "3",
    "⁴": "4",
    "⁵": "5",
    "⁶": "6",
    "⁷": "7",
    "⁸": "8",
    "⁹": "9",
    "⁺": "+",
    "⁻": "-",
})


def son_matnini_tozala(matn: str) -> float:
    toza = matn.strip().replace(",", "").replace(" ", "")
    toza = toza.translate(DARAJA_BELGILARI)
    # Masalan: "1.25×10^18" yoki "1.25×1018" -> "1.25e18"
    for belgi in ("×10^", "*10^", "x10^", "×10", "*10", "x10"):
        if belgi in toza:
            asos, daraja = toza.split(belgi, 1)
            daraja = daraja.lstrip("^")
            toza = f"{asos}e{daraja}"
            break
    return float(toza)


with open("raqamlar.txt", "r", encoding="utf-8") as fayl:
    sonlar = [son_matnini_tozala(qator) for qator in fayl if qator.strip()]

if sonlar:
    eng_katta = max(sonlar)
    eng_kichik = min(sonlar)
    ortacha = sum(sonlar) / len(sonlar)
    juft_yigindi = sum(son for son in sonlar if son % 2 == 0)

    print(f"Eng katta son: {eng_katta}")
    print(f"Eng kichik son: {eng_kichik}")
    print(f"O'rtacha: {ortacha:.2f}")
    print(f"Juft sonlar yig'indisi: {juft_yigindi}")
else:
    print("Faylda sonlar topilmadi.")