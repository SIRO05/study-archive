credit = float(input("Kredit miqdori: "))
percent = float(input("Yillik foiz stavkasi: "))
credit_years = int(input("Kredit muddati: "))

annual_percentage = (credit * percent) / 100
debt_amount = credit + (annual_percentage * credit_years)

print(f"\nFoydalanuvchi kiritgan ma'lumotlar:\n"
      f"Kredit miqdori: {credit}\n"
      f"Yillik foiz stavkasi: {percent}%\n"
      f"Kredit muddati: {credit_years} yil\n"
      )

print(f"Natija:\n"
      f"Yillik foiz: {annual_percentage:.0f}\n"
      f"Umumiy qarz miqdori: {debt_amount:.0f}\n"
      )