from random import randint

numbers = []
for i in range(15):
    numbers.append(randint(-10, 10))
print(numbers)
numbers1 = []
for i in numbers:
    if i > 0:
        numbers1.append(i)
print(numbers1)
numbers2 = []
for i in numbers:
    numbers2.append(i ** 2)
print(numbers2)