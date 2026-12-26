price = int(input("Mahsulot narxi: "))
discount = int(input("Chegirma foizi: "))

print(f"\nFoydalanuvchi kiritgan ma'lumotlar:\n"
      f"Mahsulot narxi: {price}\n"
      f"Chegirma foizi: {discount}%\n"
      )

print(f"Natija:\n"
      f"Chegirma: {int(price * discount / 100)}\n"
      f"Yangi narx: {int(price - (price * discount / 100))}")