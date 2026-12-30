# ! Python da xatoliklar bilan ishlash (Exception Handling)


# ==========================================
# 1. Mos kelmaydigan except (dastur to'xtaydi)
# ==========================================
print("\n--- 1. Mos kelmaydigan except (ZeroDivisionError ushlanmaydi) ---")
# 2/0 ZeroDivisionError beradi, lekin faqat NameError kutilgani uchun dastur to'xtaydi.
try:
    print("Salom")
    print(2 / 0)
except NameError:
    print("x yaratilmagan")
except ZeroDivisionError:
    # Mavzuni uzluksiz ko'rsatish uchun bu yerda faqat xabarni chiqaramiz7
    print("0 ga bo'lish mumkin emas (bu blok avvalgi misolda yo'q edi)")
print("Salom")


# ==========================================
# 2. Umumiy except (hamma xatoni ushlash)
# ==========================================
print("\n--- 2. Umumiy except ---")
# Qaysi xato chiqqanini ajratmasdan ushlaydi.
# Eslatma: real loyihada xatoni yashirib yubormaslik uchun aniqroq turlarni afzal ko'ring.
try:
    print("Salom")
    print(2 / 0)
except:
    print("Qandaydir xatolik yuz berdi")
print("Salom")


# ==========================================
# 3. Bir nechta aniq except bloklari
# ==========================================
print("\n--- 3. Bir nechta except bloklari ---")
# Har bir xato turiga alohida mantiq yoziladi.
try:
    print("Salom")
    print(2 / 0)
except NameError:
    print("x yaratilmagan")
except ZeroDivisionError:
    print("0 ga bo'lish mumkin emas")
print("Salom")


# ==========================================
# 4. try / except / else
# ==========================================
print("\n--- 4. try / except / else ---")
# else bloki faqat try ichida HECH QANDAY xato chiqmasa ishlaydi.
try:
    print("Salom")
    print(2)
except NameError:
    print("x yaratilmagan")
except ZeroDivisionError:
    print("0 ga bo'lish mumkin emas")
else:
    print("Xatolik yo'q")
print("Salom")


# ==========================================
# 5. try / except / else / finally
# ==========================================
print("\n--- 5. try / except / else / finally ---")
# finally xato bo'lsa ham, bo'lmasa ham doim bajariladi (fayl/ulanishni yopish uchun).
try:
    print("Salom")
    print(2)
except NameError:
    print("x yaratilmagan")
except ZeroDivisionError:
    print("0 ga bo'lish mumkin emas")
else:
    print("Xatolik yo'q")
finally:
    print("finally bloki bajarildi (tozalash/yakunlash)")


# ==========================================
# 6. Xato obyektini olish (as e) va ValueError
# ==========================================
print("\n--- 6. Xato obyektini olish (as e) va ValueError ---")
# Noto'g'ri tipga o'tkazish (masalan, "abc" -> int) ValueError beradi.
# `as e` orqali Python yaratgan asl xato matnini ko'rish mumkin.
matn = "abc"
try:
    son = int(matn)
    print(son)
except ValueError as e:
    print(f"Qiymat xatosi: {e}")


# ==========================================
# 7. Bir nechta xatoni bitta tuple ichida ushlash
# ==========================================
print("\n--- 7. Bir nechta xatoni bitta except da ushlash ---")
# Bir xil javob beriladigan xatolarni (masalan, ValueError va TypeError) birlashtirish mumkin.
try:
    natija = int("10") + None
    print(natija)
except (ValueError, TypeError) as e:
    print(f"Tip yoki qiymat xatosi: {e}")


# ==========================================
# 8. raise bilan sun'iy xato chaqirish va ushlash
# ==========================================
print("\n--- 8. raise bilan xato chaqirish ---")
# Biznes qoidasi buzilganda (masalan, manfiy son) dasturchi o'zi xato chiqaradi.
x = -1
try:
    if x < 0:
        raise ValueError("Uzur, lekin 0 dan kichik son kirita olmaysiz.")
except ValueError as e:
    print("Ushlangan xato:", e)


# ==========================================
# 9. Maxsus (Custom) Exception klassi
# ==========================================
print("\n--- 9. Maxsus (Custom) Exception ---")
# Katta loyihalarda o'z xato turini yaratish kodni o'qishli qiladi.
class ManfiyBalansXatosi(Exception):
    """Hisobda yetarli mablag' yo'qligini bildiruvchi xato."""

def pul_yechish(balans, summa):
    if summa > balans:
        raise ManfiyBalansXatosi(f"Balans yetarli emas: {balans} < {summa}")
    return balans - summa

try:
    yangi_balans = pul_yechish(500, 800)
    print("Yangi balans:", yangi_balans)
except ManfiyBalansXatosi as e:
    print("Biznes xatosi:", e)


# ==========================================
# 10. assert (faqat tekshiruv / debug uchun)
# ==========================================
print("\n--- 10. assert tekshiruvi ---")
# Shart yolg'on bo'lsa AssertionError chiqaradi.
# Muhim: foydalanuvchi kiritishini tekshirish uchun emas, ichki invariantlarni tekshirishga ishlatiladi.
yosh = 20
try:
    assert yosh >= 18, "Voyaga yetmagan foydalanuvchi"
    print("Ruxsat berildi")
except AssertionError as e:
    print("Assertion xatosi:", e)
