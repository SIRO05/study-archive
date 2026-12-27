def sum_to_n(n: int) -> int:
    """1 dan n gacha bo'lgan natural sonlar yig'indisini rekursiv hisoblaydi."""
    if n < 1:
        raise ValueError("n natural son bo'lishi kerak (n >= 1).")

    if n == 1:
        return 1

    return n + sum_to_n(n - 1)


print(sum_to_n(5))  # 15 (1 + 2 + 3 + 4 + 5)