print("Lesson 7")

#! Dictionary

# car = {
#     "name" : "BMW",
#     "origin_year" : 2025,
#     "is_electer" : False
# }

#car["name"] = "MERS" # o'zgartirish
#car["factory_coutry"] = "Germany" # qo'shish
#car.pop("is_electer") # o'chirish

#print(car.keys())
#print(car.items())

#print(car["name"], car["origin_year"])
#print(car.get("name"), car.get("origin_year")) # hato chiqarmasdan key ni topaolmasa dasturni tugatmasdan NONE deb chiqaradi

# for key, value in car.items():
#     print(key, value)

# print(type(car))
# print(car)


#! Set

# numbers = {1, 2, 3, 4, 5, 6, 6, 6, 7, 8}

# print(type(numbers))
# print(numbers)

# number = [1, 2, 3, 4, 5, 6, 6, 6, 7, 8]

# print(type(number))
# print(set(number))

# num = (1, 2, 3, 4, 5, 6, 6, 6, 7, 8)

# print(type(num))
# print(set(num))


# numbers_1 = {1, 2, 3, 4, 5}
# numbers_2 = {3, 4, 5, 6, 7, 8, 9}

# print(numbers_1.union(numbers_2)) # {1, 2, 3, 4, 5, 6, 7, 8, 9}
# print(numbers_2.difference(numbers_1)) # {8, 9, 6, 7}
# print(numbers_1.difference(numbers_2)) # {1, 2}
# print(numbers_1.intersection(numbers_2)) # {3, 4, 5}


numbers_1 = {1, 2, 4, 5}

numbers_1.add(10)
numbers_1.add(3)
numbers_1.remove(4)
numbers_1.discard(7) # hato chiqarmasdan qiymatni topaolmasa dasturni tugatmasdan chiqaradi

print(numbers_1)