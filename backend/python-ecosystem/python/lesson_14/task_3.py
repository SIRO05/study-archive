try:
    a = float(input("a = "))
    b = float(input("b = "))
    natija = a / b
except ZeroDivisionError:
    print("Xatolik: Nolga bo'lish mumkin emas!")
except ValueError:
    print("Xatolik: Iltimos, faqat son kiriting!")
else:
    print(f"Natija: {natija}")
