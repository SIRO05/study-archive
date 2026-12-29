# print("init file ishladi")


# Paket birinchi marta import qilinganda avtomatik ishlaydi.
# print("init file ishladi")  # Tekshirish uchun; real loyihada yon ta'siri bo'lmagani ma'qul.

# Re-export: ichki modullardagi funksiyalarni paket darajasiga chiqaradi.
from my_package.my_module_1_1 import my_func_1_1
from my_package.my_module_1_2 import my_func_1_2
from my_package.my_module_1_3 import my_func_1_3

# "from my_package import *" chaqirilganda qaysi nomlar chiqishini cheklaydi.
__all__ = [
    "my_func_1_1",
    "my_func_1_2",
    "my_func_1_3",
]

