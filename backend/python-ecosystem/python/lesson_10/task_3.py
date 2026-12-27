n = int(input("Nechta talaba ma'lumotini kiritasiz? "))

with open("imtihon.txt", "w", encoding="utf-8") as fayl:
    for i in range(n):
        malumot = input(f"{i+1}-talaba (Ism Baho): ")
        fayl.write(malumot + "\n")

with (
    open("imtihon.txt", "r", encoding="utf-8") as kirish_fayli,
    open("alochilar.txt", "w", encoding="utf-8") as chiqish_fayli,
):
    for qator in kirish_fayli:
        qismlar = qator.strip().split()
        if len(qismlar) >= 2:
            baho = int(qismlar[-1])
            ism = " ".join(qismlar[:-1])

            if baho >= 90:
                chiqish_fayli.write(f"{ism} - {baho}\n")

print("Jarayon yakunlandi! Natijalar 'alochilar.txt' fayliga saqlandi.")