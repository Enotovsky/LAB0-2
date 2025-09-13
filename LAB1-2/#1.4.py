a = int(input())
b = int(input())

found = False
for i in range(a, b+1):
    if i % 2 == 0:
        found = True
        print(i, end=" ")

if found == False:
    print("В это диапазоне нет чётных чисел.")