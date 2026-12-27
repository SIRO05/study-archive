from collections import Counter
import re

with open("matn.txt", "r", encoding="utf-8") as fayl:
    matn = fayl.read()

sozlar = re.findall(r"\b\w+\b", matn.lower())

jami_sozlar = len(sozlar)
sanoq = Counter(sozlar)
takrorlanmas_sozlar = len(sanoq)

print(f"Jami so'zlar soni: {jami_sozlar}")
print(f"Takrorlanmas so'zlar: {takrorlanmas_sozlar}")

if sanoq:
    eng_kop_soz, eng_kop_soni = sanoq.most_common(1)[0]
    print(f"Eng ko'p uchragan so'z: {eng_kop_soz} ({eng_kop_soni} marta)")
else:
    print("Faylda so'zlar topilmadi.")