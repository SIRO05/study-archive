def full_name(ism: str = "", familiya: str = "") -> str:
    ism_toza = ism.strip()
    familiya_toza = familiya.strip()

    if not ism_toza and not familiya_toza:
        return "Ism va familiya kiritilmagan"
    if not ism_toza:
        return f"Ismi yo‘q\nFamiliya: {familiya_toza}"
    if not familiya_toza:
        return f"Ismi: {ism_toza}\nFamiliya: yo‘q"

    return f"Ism: {ism_toza}\nFamiliya: {familiya_toza}"


ism_kiritish = input("Ismingizni kiriting: ")
familiya_kiritish = input("Familiyangizni kiriting: ")

natija = full_name(ism=ism_kiritish, familiya=familiya_kiritish)
print(natija)