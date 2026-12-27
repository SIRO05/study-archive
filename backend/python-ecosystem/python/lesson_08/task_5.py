def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


n = int(input("n sonini kiriting: "))

if n < 0:
    print("Manfiy sonlar uchun faktorial aniqlanmagan.")
else:
    print(f"{n}! = {factorial(n)}")