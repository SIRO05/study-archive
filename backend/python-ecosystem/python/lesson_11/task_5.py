class Hisoblagich:
    def __init__(self, qiymat=10):
        self.qiymat = qiymat

    def oshirish(self):
        self.qiymat += 1

    def kamaytirish(self):
        self.qiymat -= 1

    def qaytar(self):
        return self.qiymat


h = Hisoblagich()
h.oshirish()
h.oshirish()
h.kamaytirish()
print("Hozirgi qiymat:", h.qaytar())