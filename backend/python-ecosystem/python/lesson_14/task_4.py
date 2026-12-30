import math

try:
    son = float(input("Son kiriting: "))
    if son < 0:
        raise ValueError("Manfiy sonlar qabul qilinmaydi!")
    ildiz = math.sqrt(son)
except ValueError as e:
    print(f"Xatolik: {e}")
else:
    print(f"Natija: {ildiz}")
