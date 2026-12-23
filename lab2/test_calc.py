import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calc


def run_tests():
    assert calc.add(2, 3) == 5, "Ошибка в add"
    assert calc.sub(10, 4) == 6, "Ошибка в sub"
    assert calc.mul(3, 4) == 12, "Ошибка в mul"
    assert calc.div(8, 2) == 4, "Ошибка в div"
    assert calc.div(5, 0) is None, "Ошибка в div на 0"
    assert calc.power(2, 3) == 8, "Ошибка в power"
    assert calc.mod(10, 3) == 1, "Ошибка в mod"
    assert calc.percent(200, 15) == 30, f"Ошибка в percent: получено {calc.percent(200, 15)}"
    assert calc.avg(4, 6) == 5, "Ошибка в avg"
    assert calc.sqrt_val(16) == 4, "Ошибка в sqrt_val"
    assert calc.sqrt_val(-1) is None, "Ошибка в sqrt_val для отрицательного числа"
    assert calc.abs_val(-7) == 7, "Ошибка в abs_val"
    assert calc.factorial(5) == 120, "Ошибка в factorial"
    assert calc.factorial(-3) is None, "Ошибка в factorial для отрицательного числа"
    assert calc.cube(3) == 27, "Ошибка в cube"
    assert calc.cube(-2) == -8, "Ошибка в cube для отрицательного числа"


if __name__ == "__main__":
    try:
        run_tests()
        print("OK: все тесты пройдены")
        sys.exit(0)
    except AssertionError as e:
        print(f"FAIL: {e}")
        sys.exit(1)
