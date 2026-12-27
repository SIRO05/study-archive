def shape_area(shape: str, **kwargs) -> float:
    """Berilgan shakl va o'lchamlarga ko'ra yuzani hisoblaydi (kutubxonasiz)."""
    shape = shape.strip().lower()
    pi = 3.141592653589793

    if shape == "kvadrat":
        if "a" not in kwargs:
            raise ValueError("'kvadrat' uchun 'a' tomoni kiritilishi shart.")
        return kwargs["a"] ** 2

    elif shape == "to'g'ri to'rtburchak":
        if "a" not in kwargs or "b" not in kwargs:
            raise ValueError(
                "'to'g'ri to'rtburchak' uchun 'a' va 'b' tomonlari kiritilishi shart."
            )
        return kwargs["a"] * kwargs["b"]

    elif shape == "uchburchak":
        if "asos" not in kwargs or "balandlik" not in kwargs:
            raise ValueError(
                "'uchburchak' uchun 'asos' va 'balandlik' kiritilishi shart."
            )
        return 0.5 * kwargs["asos"] * kwargs["balandlik"]

    elif shape == "doira":
        if "r" not in kwargs:
            raise ValueError("'doira' uchun 'r' (radius) kiritilishi shart.")
        return pi * (kwargs["r"] ** 2)

    else:
        raise ValueError(f"Noma'lum shakl: '{shape}'")


def main_shape():
    shakl = (
        input(
            "Shakl nomini kiriting (kvadrat, to'g'ri to'rtburchak, uchburchak, doira): "
        )
        .strip()
        .lower()
    )

    try:
        if shakl == "kvadrat":
            a = float(input("a tomonini kiriting: "))
            natija = shape_area(shakl, a=a)
        elif shakl == "to'g'ri to'rtburchak":
            a = float(input("a tomonini kiriting: "))
            b = float(input("b tomonini kiriting: "))
            natija = shape_area(shakl, a=a, b=b)
        elif shakl == "uchburchak":
            asos = float(input("Asosni kiriting: "))
            balandlik = float(input("Balandlikni kiriting: "))
            natija = shape_area(shakl, asos=asos, balandlik=balandlik)
        elif shakl == "doira":
            r = float(input("Radius (r) ni kiriting: "))
            natija = shape_area(shakl, r=r)
        else:
            natija = shape_area(shakl)

        print(f"Yuzasi: {round(natija, 2)}")
    except ValueError as err:
        print(f"Xatolik: {err}")


if __name__ == "__main__":
    main_shape()