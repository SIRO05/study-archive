class BankHisobi:
    def __init__(self, balans: float = 0):
        self.__balans = balans

    @property
    def balans(self) -> float:
        return self.__balans

    def _set_balans(self, yangi_balans: float):
        self.__balans = yangi_balans

    def deposit(self, miqdor: float):
        if miqdor <= 0:
            print("Kiritiladigan summa 0 dan katta bo'lishi kerak.")
            return
        self.__balans += miqdor
        print(f"Hisobga {self._format_sum(miqdor)} qo'shildi.")

    def withdraw(self, miqdor: float):
        if miqdor <= 0:
            print("Yechiladigan summa 0 dan katta bo'lishi kerak.")
            return
        if miqdor > self.__balans:
            print("Hisobda mablag' yetarli emas.")
            return
        self.__balans -= miqdor
        print(
            f"{self._format_sum(miqdor)} so'm yechildi. "
            f"Yangi balans: {self._format_sum(self.__balans)}"
        )

    @staticmethod
    def _format_sum(qiymat: float) -> str:
        return f"{qiymat:g}"


class BiznesHisob(BankHisobi):
    def withdraw(self, miqdor: float):
        if miqdor <= 0:
            print("Yechiladigan summa 0 dan katta bo'lishi kerak.")
            return

        komissiya = miqdor * 0.05
        jami_yechiladigan = miqdor + komissiya

        if jami_yechiladigan > self.balans:
            print("Hisobda mablag' va komissiya uchun mablag' yetarli emas.")
            return

        self._set_balans(self.balans - jami_yechiladigan)
        print(
            f"{self._format_sum(miqdor)} so'm yechildi "
            f"(komissiya bilan {self._format_sum(jami_yechiladigan)}). "
            f"Yangi balans: {self._format_sum(self.balans)}"
        )


hisob = BiznesHisob()
hisob.deposit(1000)
hisob.withdraw(100)