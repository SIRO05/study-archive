class Shakl:
    def yuza(self):
        pass


class Doira(Shakl):
    def __init__(self, radius: float):
        self.radius = radius

    def yuza(self):
        return 3.14 * self.radius ** 2


class Kvadrat(Shakl):
    def __init__(self, tomon: float):
        self.tomon = tomon

    def yuza(self):
        return self.tomon ** 2


r = float(input("Doira radiusini kiriting: "))
a = float(input("Kvadrat tomonini kiriting: "))

figuralar = [Doira(r), Kvadrat(a)]

for shakl in figuralar:
    nomi = shakl.__class__.__name__
    natija = shakl.yuza()
    print(f"{nomi} yuzi: {int(natija) if natija.is_integer() else natija}")


# Misol uchun kirish (r = 5, a = 5)5
