#test2
while True:
    print("\nВыберите действие: +, -, *, /")
    print("Для выхода введите q")

    действие = input("Действие: ")
#test
    if действие == "q":
        break

    if действие not in ["+", "-", "*", "/"]:
        print("Неизвестное действие")
        continue

    try:
        a = float(input("Первое число: "))
        b = float(input("Второе число: "))
    except ValueError:
        print("Введите числа, например 5 или 2.5")
        continue

    if действие == "+":
        результат = a + b
    elif действие == "-":
        результат = a - b
    elif действие == "*":
        результат = a * b
    elif действие == "/":
        if b == 0:
            print("На ноль делить нельзя")
            continue
        результат = a / b
    print("Результат:", результат)
