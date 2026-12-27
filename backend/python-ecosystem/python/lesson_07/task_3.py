matn = input("Matnni kiriting: ")

sozlar = matn.split()
hisob = {}

for soz in sozlar:
    hisob[soz] = hisob.get(soz, 0) + 1

print(hisob)