# ! Ierarxiya: code -> function -> class -> module (.py) -> package (papka + __init__.py)

#? 1-usul: Aniq import (qaysi funksiya qaysi moduldan kelgani darhol ko'rinadi)
# from my_package.my_module_1_1 import my_func_1_1
# from my_package.my_module_1_2 import my_func_1_2
# from my_package.my_module_1_3 import my_func_1_3

#? 2-usul: __init__.py orqali paket darajasidan import
# from my_package import my_func_1_1
# from my_package import my_func_1_2
# from my_package import my_func_1_3

#? 3-usul: __all__ ro'yxati asosida import (kichik darsda qulay, katta loyihada ehtiyot bo'ling)
from my_package import *

# Terminalda lesson_13 papkasidan turib python3 main.py deb ishga tushiring
print("--- Python Module and Package ---")

my_func_1_1()
my_func_1_2()
my_func_1_3()



# ! The Python Standard Library (standart kutubxona — o'rnatmasdan ishlaydi)

# import math                      # Butun modulni import qilish: math.sqrt(), math.cos()
# from math import sqrt            # Faqat bitta funksiyani import qilish
from math import cos, radians, sqrt  # Kerakli funksiyalarni aniq ajratib olish

print("\n--- Python Standard Library ---")

# Kvadrat ildiz: 225 ning ildizi -> 15.0 (float qaytaradi)
a = sqrt(225)

# Diqqat: math.cos() radian kutadi, gradus emas!
# cos(180) -> -0.5984600690578581 (180 radian)
# cos(radians(180)) -> -1.0 (180 gradus)
cosinus_gradus = cos(radians(180))
cosinus_radian = cos(180)

print(a)               # 15.0
print(cosinus_gradus)  # -1.0
print(cosinus_radian)  # -0.5984600690578581
