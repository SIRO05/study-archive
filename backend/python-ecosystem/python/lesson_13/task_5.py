from datetime import datetime
import math

# 1. math moduli: ildiz olish va kosinus
son = 225
ildiz = math.sqrt(son)

burchak_gradus = 180
kosinus_gradus = math.cos(math.radians(burchak_gradus))
kosinus_radian = math.cos(burchak_gradus)

print(f"{son} ning kvadrat ildizi: {ildiz}")
print(f"cos({burchak_gradus} gradus): {kosinus_gradus}")
print(f"cos({burchak_gradus} radian): {kosinus_radian}")

# 2. datetime moduli: bugungi sana va vaqt
hozir = datetime.now()
print("Bugungi sana va vaqt:", hozir.strftime("%Y-%m-%d %H:%M:%S"))
