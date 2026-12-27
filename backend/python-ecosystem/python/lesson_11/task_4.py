class Tortburchak:
    def __init__(self, uzunlik, en):
        self.uzunlik = uzunlik
        self.en = en

    def yuza(self):
        return self.uzunlik * self.en

    def perimetr(self):
        return 2 * (self.uzunlik + self.en)


t1 = Tortburchak(4, 5)
print("Yuza:", t1.yuza())
print("Perimetr:", t1.perimetr())