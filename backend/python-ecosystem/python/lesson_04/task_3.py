num = int(input("Sonni kiriting: "))

if num < 0:
    print(f'\nFoydalanuvchi kiritga son: "{num}" bu "Manfiy son"')
elif num == 0:
    print(f'Siz kiritgan {num} son "Juft" ham "Toq" ham emas')
else:
    print(f'\nFoydalanuvchi kiritga son: "{num}" bu "Musbat son"')