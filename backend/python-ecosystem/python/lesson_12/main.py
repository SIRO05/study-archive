# ! Inheretence - voris olish
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass must implement this method")

# Child class
class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

    
# Usage
dog = Dog("Bubby")
cat = Cat("Whiskers")

print("\n--- Inheretence ---")
print(dog.speak()) # Output: Bubby says Woof!
print(cat.speak()) # Output: Whiskers says Meow!



# ! Polimorphism -> Method Overriding and Method Overloading
# ? Method Overriding - qayta yozish
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

# Usage
animal = Animal()
dog = Dog()

print("\n--- Polimorphism -> Method Overriding ---")
animal.sound() # Output: Animal makes a sound
dog.sound() # Output: Animal makes a sound


# ? Method Overloading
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
print("\n--- Polimorphism -> Method Overloading ---")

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



# ! Encapsulation (Inkapsulyatsiya)
# Ma'nosi: Ma'lumotlarni (atributlarni) tashqi to'g'ridan-to'g'ri aralashuvdan himoyalash
# va ularga faqat maxsus metodlar (Getter va Setter) orqali kirishni ta'minlash.

class Person:
    def __init__(self, name, age):
        # Atribut oldidan ikkita pastki chiziq (__) qo'yilsa, u PRIVATE (yopiq) bo'ladi.
        # Ya'ni, klassdan tashqarida obj1.__name deb to'g'ridan-to'g'ri murojaat qilib bo'lmaydi.
        self.__name = name  # Private atribut
        self.__age = age    # Private atribut

    # GETTER metodi — yopiq (__name) ma'lumotni tashqariga o'qib berish (olish) uchun ishlatiladi
    def get_name(self):
        return self.__name

    # SETTER metodi — yopiq (__name) ma'lumotni xavfsiz tarzda o'zgartirish (yangilash) uchun ishlatiladi
    # (Bu yerda qo'shimcha shartlar ham yozish mumkin, masalan: bo'sh matn kiritmaslik)
    def set_name(self, name):
        self.__name = name


# Klassdan yangi obyekt yaratamiz (boshlang'ich qiymatlar bilan)
obj1 = Person(name='Siro', age=25)

# obj1.__name = 'Shiro' -> XATO beradi (yoki yangi atribut ochib yuboradi), chunki u private.
# Shuning uchun qiymatni maxsus Setter metodi orqali o'zgartiramiz:
obj1.set_name('Shiro')

print("\n--- Encapsulation ---")
# O'zgargan qiymatni ekranga chiqarish uchun Getter metodidan foydalanamiz:
print(obj1.get_name())  # Natija: Shiro


# ? Python'da Inkapsulyatsiyaning o'ziga xos (kuchsiz/qat'iy bo'lmagan) jihatlari
# Java, C++ va C# dan farqli o'laroq, Python'da haqiqiy (100% yopiq) "private" o'zgaruvchi yo'q.
# Python'da bu tushuncha "Name Mangling" (nomni o'zgartirib yashirish) mexanizmi orqali ishlaydi.

obj2 = Person(name='James', age=23)

# 1. NAME MANGLING (Nomni buzib yashirish):
# Python __age atributini butunlay bloklamaydi, shunchaki orqa fonda uning nomini
# "_KlassNomi__atributNomi" (_Person__age) ko'rinishiga o'zgartirib qo'yadi.
# Shu sababli, quyidagi usul bilan yopiq atributni tashqaridan ham bemalol o'zgartirish mumkin:
obj2._Person__age = 28

# 2. XAVFLI / CHALG'ITUVCHI JIHATI (Yangi atribut ochilib qolishi):
# Bu qator yopiq bo'lgan "__name" atributini O'ZGARTIRMAYDI!
# Aksincha, obj2 obyekti ichida yangi, oddiy "_name" (protected ko'rinishidagi) atribut yaratib qo'yadi.
# Asl "__name" esa 'James' ligicha qolaveradi (xato ham bermaydi, bu esa mantiqiy xatolarga olib keladi).
obj2._name = "Bob"

# O'zgarmagan asl yopiq atributni o'qish ("Bob" emas, 'James' chiqadi):
print(obj2._Person__name)  # Natija: James

# Tashqaridan buzib kirib o'zgartirilgan yopiq atributni o'qish:
print(obj2._Person__age)   # Natija: 28

"""Xulosa: Python'da inkapsulyatsiya texnik taqiq emas, 
balki dasturchilar o'rtasidagi o'zaro kelishuv 
("We are all consenting adults here" - "Hammamiz katta odamlarmiz") 
tamoyiliga asoslanadi."""



# ! Abstraction (Abstraksiya)
# Ma'nosi: Murakkab ichki tafsilotlarni yashirib, faqat eng zarur imkoniyatlarni (shablonni) ko'rsatish.
# Boshqacha aytganda, meros oluvchi (voris) klasslar uchun majburiy "qoida/shartnoma" yaratish.

# Python'da abstraksiya qilish uchun o'rnatilgan 'abc' (Abstract Base Classes) modulidan foydalaniladi:
from abc import ABC, abstractmethod

# 1. ABSTRAKT SINF (Shablon klass)
# ABC dan meros olgan klass abstrakt hisoblanadi.
# QOIDA: Abstrakt klassning o'zidan to'g'ridan-to'g'ri obyekt yaratib bo'lmaydi (Animal() -> XATO beradi!).
class Animal(ABC):
    
    # ABSTRAKT METOD (@abstractmethod dekoratori bilan yoziladi):
    # Bu yerda metodning tanasi (kodi) yozilmaydi (shunchaki 'pass' qo'yiladi).
    # MAJBURIYAT: Animal'dan meros olgan HAR QANDAY klass 'sound' metodini o'zicha yozishi SHART!
    @abstractmethod
    def sound(self):
        pass

    # ODDIY (Konkret) METOD:
    # Abstrakt klass ichida tayyor ishlaydigan oddiy metodlar ham bo'lishi mumkin.
    # Voris klasslar buni qayta yozmasdan, tayyor holda meros qilib olaveradi.
    def sleep(self):
        print("Animal is sleeping")

# 2. ABSTRAKT SINFDAN MEROS OLGAN VORIS SINF
class Dog(Animal):
    # Agar bu yerda 'sound' metodini yozmasak, Dog() obyektini yaratishda TypeError xatosi chiqadi.
    # Shuning uchun ota klassning majburiy talabini bajaramiz:
    def sound(self):
        print("Dog barks")

# 3. SINOV (Ishlatib ko'rish)
# a = Animal()  -> XATO! Abstrakt klassdan obyekt olib bo'lmaydi.
print("\n--- Abstraction ---")

my_dog = Dog()     # To'g'ri! Chunki Dog barcha abstrakt metodlarni amalga oshirgan.
my_dog.sound()     # Natija: Dog barks (Dog o'zi yozgan metod ishlaydi)
my_dog.sleep()     # Natija: Animal is sleeping (Animal'dan tayyor meros olingan metod ishlaydi)


'''Agar voris klass (Cat yoki Bird) ichida ota klassdagi @abstractmethod 
qayta yozilmasa (realizatsiya qilinmasa), Python TypeError: 
Can't instantiate abstract class ... without an implementation for abstract 
method ... xatoligini beradi.
Diqqat: bu xatolik klassni e’lon qilayotganda emas, balki aynan o‘sha 
klassdan obyekt yaratishga (Cat()) uringan paytda yuzaga keladi.'''
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

    @abstractmethod
    def move(self):
        pass

# 1-HOLAT: Birorta ham abstrakt metod yozilmagan voris klass
class Cat(Animal):
    def sleep(self):
        print("Cat is sleeping")

# 2-HOLAT: Abstrakt metodlardan faqat bittasi yozilib, ikkinchisi qolib ketgan klass
class Bird(Animal):
    def sound(self):
        print("Bird chirps")
    # 'move' metodi yozilmay qoldi!

# --- XATOLIK YUZAGA KELADIGAN JOY ---
# Klasslarni yaratishda xato chiqmaydi, lekin obyekt olishda Python to'xtatadi:
my_cat = Cat()



# ! Class diagrammalar -> UML (Unified Modeling Language)
# ? diagrams.net
