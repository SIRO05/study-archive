for num in range(10, 101, 200): # yoki 10, 101, 2
    if num == 100:
        print(num)
    else:
        print(num, end=", ")

# Yoki:
# print(*range(10, 101, 2), sep=", ")