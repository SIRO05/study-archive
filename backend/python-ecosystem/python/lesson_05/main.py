print("Lesson_5")

'''
#? range(5) -> 0,1,2,3,4
counter = 0

for i in range(5):
    print(f'"Salom" so\'zi {i} marta aylandi')
    counter = counter + 1

print("Sikl qadamlari soni: ", counter)


#? range(2, 8) -> 2,3,4,5,6,7
counter = 0

for i in range(2, 8):
    print(f'"Salom" so\'zi {i} marta aylandi')
    counter = counter + 1

print("Sikl qadamlari soni: ", counter)


#? range(2, 8, 2) -> 2,4,6
counter = 0

for i in range(2, 8, 2):
    print(f'"Salom" so\'zi {i} marta aylandi')
    counter = counter + 1

print("Sikl qadamlari soni: ", counter)
'''



# j = 0
# counter = 0

# while j < 5:
#     print(f'"Salom" so\'zi {j} marta aylandi')
#     j += 1
#     counter += 1

# print("While sikl qadamlari soni: ", counter)


while True:
    son = int(input("Sonni kiriting: "))

    if son == 0:
        break
    else:
        if son % 2 == 0:
            print(f"{son} bu jufr son")
        else:
            print(f"{son} bu toq son")


for i in range(5):
    if i == 2:
        print(i)
    break

for i in range(5):
    if i == 2:
        continue
    print(i)

for i in range(5):
    if i == 2:
        continue
    elif i == 4:
        break
    print(i)


for i in range(10):
    for j in range(5):
        print(i * 10 + j + 1, end=" ")
    print(" ")


son = 1

for i in range(10):
    for j in range(5):
        print(son, end=" ")
        son += 1
    print()