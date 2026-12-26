grade = int(input("Talabaning bahosini kiriting: "))

if grade >= 0 and grade <= 100:
    if grade >= 90:
        print(f'Talabaning bahosi: {grade} ball, "A\'lo"')
    elif grade >= 75:
        print(f'Talabaning bahosi: {grade} ball, "Yaxsh"')
    elif grade >= 50:
        print(f'Talabaning bahosi: {grade} ball, "Qoniqarli"')
    else:
        print(f'Talabaning bahosi: {grade} ball, "Qoniqarsiz"')
else:
    print("Mavjut bo'lmadan balni kiritingiz.")