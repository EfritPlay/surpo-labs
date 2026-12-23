# Простой калькулятор для лабораторной работы 2

def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        return None
    return a / b


def power(a, b):
    return a ** b


def mod(a, b):
    if b == 0:
        return None
    return a % b


def percent(a, b):
    return round(a * b / 100, 2)


def avg(a, b):
    return (a + b) / 2


def sqrt_val(a):
    if a < 0:
        return None
    return a ** 0.5


def abs_val(a):
    return abs(a)


def factorial(n):
    if n < 0 or int(n) != n:
        return None
    res = 1
    for i in range(2, int(n) + 1):
        res *= i
    return res


def cube(a):
    return a ** 3


def main():
    while True:
        print("1 - сложение")
        print("2 - вычитание")
        print("3 - умножение")
        print("4 - деление")
        print("5 - возведение в степень")
        print("6 - остаток от деления")
        print("7 - процент от числа")
        print("8 - среднее арифметическое")
        print("9 - квадратный корень")
        print("10 - модуль числа")
        print("0 - выход")
        choice = input("Выберите операцию: ")
        if choice == "0":
            break
        if choice in ("9", "10"):
            a = float(input("Число: ").replace(",", "."))
            if choice == "9":
                res = sqrt_val(a)
                print("Нельзя извлечь корень из отрицательного числа" if res is None else f"Результат: {res}")
            else:
                print("Результат:", abs_val(a))
            continue
        a = float(input("Первое число: ").replace(",", "."))
        b = float(input("Второе число: ").replace(",", "."))
        if choice == "1":
            print("Результат:", add(a, b))
        elif choice == "2":
            print("Результат:", sub(a, b))
        elif choice == "3":
            print("Результат:", mul(a, b))
        elif choice == "4":
            if b == 0:
                print("На ноль делить нельзя")
            else:
                print("Результат:", div(a, b))
        elif choice == "5":
            print("Результат:", power(a, b))
        elif choice == "6":
            if b == 0:
                print("На ноль делить нельзя")
            else:
                print("Результат:", mod(a, b))
        elif choice == "7":
            print("Результат:", percent(a, b))
        elif choice == "8":
            print("Результат:", avg(a, b))
        else:
            print("Нет такой операции")


if __name__ == "__main__":
    main()
