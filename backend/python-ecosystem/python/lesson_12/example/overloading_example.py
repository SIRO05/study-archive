# 1-usul: Standart qiymat (c=None) orqali
class MathUtils1:
    def add(self, a, b, c=None):
        if c is not None:
            return a + b + c
        return a + b

# 2-usul: *args orqali (istalgancha son qabul qiladi)
class MathUtils2:
    def add(self, *args):
        return sum(args)


"""Python da Java, C++ va C# dagidek klassik Method Overloading yo'q.
Agar bitta klass ichida bir xil nomli ikkita method yozilsa, 
keyingisi avvalgisini ustidan yozib (overwrite qilib) yuboradi."""


# Tekshirib ko'rish:
math1 = MathUtils1()
print("--- 1-usul natijalari ---")
print("2 ta butun son:", math1.add(5, 10))
print("2 ta kasr son:", math1.add(5.5, 2.3))
print("3 ta butun son:", math1.add(1, 2, 3))

math2 = MathUtils2()
print("\n--- 2-usul natijalari ---")
print("2 ta butun son:", math2.add(5, 10))
print("2 ta kasr son:", math2.add(5.5, 2.3))
print("3 ta butun son:", math2.add(1, 2, 3))
print("5 ta son:", math2.add(1, 2, 3, 4, 5))