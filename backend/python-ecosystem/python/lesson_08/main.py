print("Lesson_8")


# def sey_hi():
#     print("Hi 24-B groups students!")
#     print("Hi JDU students")

# sey_hi()
# sey_hi()
# sey_hi()


# def sey_hi(name):
#     print(f"Hi {name}")
#     print("Hi JDU students")

# sey_hi("Siro")
# sey_hi("Rimuru")
# sey_hi(name = "Ri-Yoru")


# def start_stop(command):
#     command = command.lower()
#     if command == "start":
#         print("Started")
#     elif command == "stop":
#         print("Stopped")
#     else:
#         print("Your entered wrong command.")

# command = input("Enter your command: ")
# start_stop(command)


# def sum(a, b):
#     return a + b
# summa = sum(4, 5)
# print(summa)

# def sum(a, b):
#     return a + b
# summa = sum(a = 4, b = 5)
# print(summa)

# def sum(a, b):
#     return a + b
# summa = sum(4, b = 5)  # ikkinchi dan turgan parametirini va argumentini kiritsa birinchi turgan argumentning parametrini o'zi topib oladi.
# print(summa)

# def sum(a, b):
#     return a + b
# summa = sum(a = 4, 5)  #! bu notog'ri
# print(summa)


# def powNumber(number, degree):
#     """
#     bu funktsiya
#     """
#     return number**degree

# num1 = int(input("Enter number "))
# degree = int(input("Enter degree "))
# res1 = powNumber(num1, degree)
# print(powNumber.__doc__)
# print(res1)


a = 10 # bu global qiymat
def sum(a, b):
    print(a) # bu local qiymatni chiqaradi
    return a + b
summa = sum(a = 4, b = 5)
print(summa)
print(a) # global qiymatni chiqaradi

