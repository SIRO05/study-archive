num_1 = int(input("Birinchi sonni kiriting: "))
num_2 = int(input("Ikkinchi sonni kiriting: "))
num_3 = int(input("Uchinchi sonni kiriting: "))

if num_1 >= num_2 and num_1 >= num_3:
    large_num = num_1
elif num_2 >= num_1 and num_2 >= num_3:
    large_num = num_2
else:
    large_num = num_3

print(f"Birinchi son: {num_1}\
      \nIkkinchi son: {num_2}\
      \nUchinchi son: {num_3}")
print(f"\nEng katta son: {large_num}")