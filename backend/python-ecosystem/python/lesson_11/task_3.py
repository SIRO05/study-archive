class Talaba:
    def __init__(self, ism, yosh, fakultet):
        self.ism = ism
        self.yosh = yosh
        self.fakultet = fakultet

    def talaba_malumotlari(self):
        print(f"Ismi: {self.ism}, Yoshi: {self.yosh}, Fakulteti: {self.fakultet}")


talaba1 = Talaba("Siro", 25, "Dasturlash")
talaba1.talaba_malumotlari()