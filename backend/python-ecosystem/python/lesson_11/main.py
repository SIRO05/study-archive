from datetime import datetime as time # Modul

print("Lesson_11")

class Student: # class
    university = "JDU" # class variable          UMUMIY

    def __init__(self, name:str, age, group, jdu_id): # kostructor - yangi obyektni ma'lumotlarini saqlaberadi.
        self.name = name # instanse variable
        self.age = age
        self.group = group
        self.jdu_id = jdu_id

    def info(self): # method
        return f"Mening ismim {self.name}. Men {self.age} yoshdaman. Men {self.group} da o'qiyman."

    def course_finder(self):
        enter_year = str(self.jdu_id)[0] + str(self.jdu_id)[1]
        delta = time.now().year - (int(str(self.jdu_id)[0]) * 1000 + int(enter_year)) + 1
        return delta

t1 = Student("Jamshid", 21, "24B", 2401234)
t2 = Student("Salima", 20, "24B", 2401289)

info1 = t1.info()
info2 = t2.info()

print(info1)
print(info2)
t2.name = "Karima"
print(t2.name)


# Konstruktosiz class. Class da konstruktor bo'lishi shart emas.
class Roles:
    USER = "user"
    ADMIN = "admin"
    SUPERUSER = "superuser"

print(Roles.USER)
print(t1.university)