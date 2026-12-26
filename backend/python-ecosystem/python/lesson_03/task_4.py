a = float(input(f"Uchburchakning uch tomonini (a, b, c) kiriting\n"
                f"\nTomon a: "))
b = float(input("Tomon b: "))
c = float(input("Tomon c: "))

P = a + b + c
p = P / 2
S = (p * (p - a) * (p - b) * (p - c)) ** (1/2)

print(f"\nFoydalanuvchi kiritgan ma'lumotlar:\n"
      f"Tomon a: {a}\n"
      f"Tomon b: {b}\n"
      f"Tomon c: {c}\n")

print(f"Natija:\n"
      f"Perimert: {P:.0f}\n"
      f"Yuza: {S:.4f}"
      )