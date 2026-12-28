class Avtomobil:
    def __init__(self, model: str, yil: int, tezlik: int):
        self.model = model
        self.yil = yil
        self.tezlik = tezlik

    def harakatlan(self):
        print(f"{self.model} avtomobili {self.tezlik} km/soat tezlikda harakatlanmoqda!")


class Elektromobil(Avtomobil):
    def __init__(self, model: str, yil: int, tezlik: int, batareya_quvvati: str):
        super().__init__(model, yil, tezlik)
        self.batareya_quvvati = batareya_quvvati

    def harakatlan(self):
        print(
            f"{self.model} elektromobili harakatlanmoqda! "
            f"Batareya: {self.batareya_quvvati}"
        )


a1 = Elektromobil("Tesla", 2023, 150, "100 kWh")
a1.harakatlan()
