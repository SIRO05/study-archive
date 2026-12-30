def yuzga_bolish(sonlar):
    if not sonlar:
        raise ValueError("Bo'sh ro'yxat!")

    natijalar = []
    for son in sonlar:
        if not isinstance(son, (int, float)) or isinstance(son, bool):
            raise TypeError(f"Noto'g'ri element: {son}")
        if son == 0:
            raise ZeroDivisionError("Nolga bo'lish mumkin emas!")
        natijalar.append(son / 100)

    return natijalar


sinov_royxatlar = [
    [25, 0, 10],
    [],
    [25, 50, 100],
]

for royxat in sinov_royxatlar:
    try:
        natija = yuzga_bolish(royxat)
        print(f"{royxat} => {natija}")
    except (ValueError, ZeroDivisionError, TypeError) as e:
        print(f"{royxat} => Xatolik: {e}")
