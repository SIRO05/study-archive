num = int(input("Sonni kiriting: "))

for height in range(1, num + 1):
    for length in range(1, num + 1):
        print(height * length, end=" ")
    print()