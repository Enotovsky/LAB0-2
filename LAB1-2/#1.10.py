while True:
    num = input().strip().lower()
    if num == "стоп":
        break
    else:
        try:
            print(float(num))
        except ValueError:
            print(f'Ошибка: введите число или "стоп".')