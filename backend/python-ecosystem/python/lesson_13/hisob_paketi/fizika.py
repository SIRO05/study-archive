def tezlik(masofa, vaqt):
    """v = s / t formulasi bo'yicha tezlikni hisoblaydi."""
    if vaqt == 0:
        raise ValueError("Vaqt 0 ga teng bo'lishi mumkin emas.")
    return masofa / vaqt


def kuch(massa, tezlanish):
    """F = m * a formulasi bo'yicha kuchni hisoblaydi."""
    return massa * tezlanish
