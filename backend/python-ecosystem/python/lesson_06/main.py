print("Lesson_6")

#! Lists (mutable)
# numbers = [1, 2, 3, 4, 3, 5, 6, 7, 8, 9]
# print(type(numbers))
# print(numbers)
# print(numbers[4])
# print(numbers[-1])

#? Methods
# print(len(numbers))
# print(numbers[:3])
# print(numbers[1:3])
# print(numbers[1::2])

# num_1 = [1, 2, 3]
# num_2 = [4, 5, 6]
# print(num_1 + num_2)
# print(num_1 * 3)

# numbers.append(10)
# numbers.insert(4,5)
# numbers.pop() # oxirgi elementni o'chiradi
# numbers.pop(1)

# print(numbers.count(3))
# print(numbers.index(3))


#! Tuples (emutable)
# t_numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# print(type(t_numbers))
# print(t_numbers)
# print(t_numbers[4])
# print(t_numbers[-1])

#? Methods
# print(len(t_numbers))
# print(t_numbers.index(3))
# print(t_numbers.count(3))


numbers = [1, 2, 3, 4, 3, 5, 6, 7, 8, 9]

# odd_numbers = []

# for i in numbers:
#     if i % 2 == 0:
#         odd_numbers.append(i)
# print(odd_numbers)


odd_numbers = [i for i in numbers if i % 2 != 0]
print(odd_numbers)