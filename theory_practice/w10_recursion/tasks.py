"""Задания по рекурсии (10. nädal).

Замени pass своим решением.

Правила:
- 01-08: только рекурсия, без for/while, comprehensions и готовых функций,
  которые решают задачу целиком (sum, max, reversed, ** и т.п.). Срезы можно.
- 09-13: структура вложенная. Цикл for по элементам ОДНОГО уровня можно,
  вглубь уходи рекурсией.
- Исходные списки, строки и словари не меняй.
- Можно писать свои вспомогательные функции.

Запусти файл: внизу проверка покажет OK/FAIL по каждому случаю.
"""


def sum_odd(n: int) -> int:
    """01. Верни сумму нечётных чисел от 1 до n включительно.

    n >= 0.
    sum_odd(7) -> 1 + 3 + 5 + 7 = 16
    sum_odd(8) -> 16
    sum_odd(0) -> 0
    """
    pass


def count_char(text: str, char: str) -> int:
    """02. Посчитай, сколько раз символ char встречается в text.

    Метод str.count использовать нельзя.
    count_char("banana", "a") -> 3
    """
    pass


def multiply(a: int, b: int) -> int:
    """03. Умножь неотрицательные целые a и b, используя только сложение.

    Оператор * использовать нельзя.
    multiply(4, 3) -> 12
    """
    pass


def reverse_list(items: list) -> list:
    """04. Верни НОВЫЙ список с элементами в обратном порядке.

    Исходный список должен остаться прежним.
    reverse_list([1, 2, 3]) -> [3, 2, 1]
    """
    pass


def only_digits(text: str) -> str:
    """05. Верни строку только из цифр text, в том же порядке.

    Можно использовать str.isdigit для одного символа.
    only_digits("a1b22c3") -> "1223"
    """
    pass


def max_digit(n: int) -> int:
    """06. Верни самую большую цифру неотрицательного целого n.

    Не превращай число в строку. Подсказка: // и %.
    max_digit(3917) -> 9
    """
    pass


def collatz_steps(n: int) -> int:
    """07. Сколько шагов нужно, чтобы из n (n >= 1) получить 1.

    Шаг: чётное n делим на 2, нечётное заменяем на 3 * n + 1.
    collatz_steps(1) -> 0
    collatz_steps(6) -> 8   (6, 3, 10, 5, 16, 8, 4, 2, 1)
    """
    pass


def fibonacci(n: int) -> int:
    """08. Верни n-е число Фибоначчи: 0, 1, 1, 2, 3, 5, 8, ...

    fibonacci(0) -> 0, fibonacci(1) -> 1, fibonacci(10) -> 55.
    Дополнительно: сделай так, чтобы fibonacci(80) считался мгновенно
    (запоминай уже посчитанные значения в словаре).
    """
    pass


def nested_max(nested: list) -> int | None:
    """09. Верни наибольшее число во вложенном списке любой глубины.

    Если чисел нет совсем, верни None.
    nested_max([1, [5, [2]], 3]) -> 5
    nested_max([[], [[]]]) -> None
    """
    pass


def count_keys(data: dict) -> int:
    """10. Посчитай все ключи во вложенном словаре на всех уровнях.

    count_keys({"a": 1, "b": {"c": 2, "d": {"e": 3}}}) -> 5
    """
    pass


def find_path(data: dict, key: str) -> list | None:
    """11. Верни путь из ключей до ключа key во вложенном словаре.

    Ключи проверяются в порядке словаря, вглубь сразу (как в лабиринте:
    зашёл в ветку, проверил её целиком, потом следующая).
    Если ключа нет, верни None.
    find_path({"a": {"b": {"c": 1}}, "d": 2}, "c") -> ["a", "b", "c"]
    find_path({"a": {"b": {"c": 1}}, "d": 2}, "d") -> ["d"]
    """
    pass


def hanoi_moves(n: int, source: str, target: str, spare: str) -> list:
    """12. Ханойские башни: верни список ходов, чтобы перенести n дисков.

    Ход — кортеж (откуда, куда). Большой диск нельзя класть на меньший.
    Идея: перенеси n - 1 дисков на spare, самый большой на target,
    потом n - 1 дисков со spare на target.
    hanoi_moves(1, "A", "C", "B") -> [("A", "C")]
    hanoi_moves(2, "A", "C", "B") -> [("A", "B"), ("A", "C"), ("B", "C")]
    """
    pass


def pascal_row(n: int) -> list:
    """13. Верни n-ю строку треугольника Паскаля (нумерация с 0).

    Каждое число — сумма двух чисел над ним.
    pascal_row(0) -> [1]
    pascal_row(1) -> [1, 1]
    pascal_row(4) -> [1, 4, 6, 4, 1]
    Строка n строится из строки n - 1. Чтобы сложить соседние пары,
    напиши вспомогательную рекурсивную функцию (здесь тоже без циклов).
    """
    pass


# ---------------------------------------------------------------------------
# Проверка — не меняй.
# ---------------------------------------------------------------------------

_results = {"ok": 0, "fail": 0}


def check(name: str, actual, expected) -> None:
    """Print OK or FAIL for one case."""
    passed = actual == expected
    _results["ok" if passed else "fail"] += 1
    status = "OK  " if passed else "FAIL"
    print(f"{status} {name}: получено {actual!r}, ожидалось {expected!r}")


def run_checks(checks: list) -> None:
    """Run every group of checks, an error in one group does not stop the others."""
    for group in checks:
        try:
            group()
        except Exception as error:
            _results["fail"] += 1
            print(f"FAIL {group.__name__}: ошибка {type(error).__name__}: {error}")
    print(f"\nИтог: OK {_results['ok']}, FAIL {_results['fail']}")


def _check_01():
    check("01 sum_odd(7)", sum_odd(7), 16)
    check("01 sum_odd(8)", sum_odd(8), 16)
    check("01 sum_odd(1)", sum_odd(1), 1)
    check("01 sum_odd(0)", sum_odd(0), 0)


def _check_02():
    check("02 count_char('banana', 'a')", count_char("banana", "a"), 3)
    check("02 count_char('banana', 'x')", count_char("banana", "x"), 0)
    check("02 count_char('', 'a')", count_char("", "a"), 0)


def _check_03():
    check("03 multiply(4, 3)", multiply(4, 3), 12)
    check("03 multiply(5, 0)", multiply(5, 0), 0)
    check("03 multiply(0, 7)", multiply(0, 7), 0)
    check("03 multiply(1, 9)", multiply(1, 9), 9)


def _check_04():
    original = [1, 2, 3]
    check("04 reverse_list([1, 2, 3])", reverse_list(original), [3, 2, 1])
    check("04 исходный список не изменился", original, [1, 2, 3])
    check("04 reverse_list([])", reverse_list([]), [])


def _check_05():
    check("05 only_digits('a1b22c3')", only_digits("a1b22c3"), "1223")
    check("05 only_digits('abc')", only_digits("abc"), "")
    check("05 only_digits('')", only_digits(""), "")


def _check_06():
    check("06 max_digit(3917)", max_digit(3917), 9)
    check("06 max_digit(0)", max_digit(0), 0)
    check("06 max_digit(5)", max_digit(5), 5)
    check("06 max_digit(1000)", max_digit(1000), 1)


def _check_07():
    check("07 collatz_steps(1)", collatz_steps(1), 0)
    check("07 collatz_steps(6)", collatz_steps(6), 8)
    check("07 collatz_steps(7)", collatz_steps(7), 16)


def _check_08():
    check("08 fibonacci(0)", fibonacci(0), 0)
    check("08 fibonacci(1)", fibonacci(1), 1)
    check("08 fibonacci(10)", fibonacci(10), 55)
    check("08 fibonacci(20)", fibonacci(20), 6765)


def _check_09():
    check("09 nested_max([1, [5, [2]], 3])", nested_max([1, [5, [2]], 3]), 5)
    check("09 nested_max([[-3], [-1, [-7]]])", nested_max([[-3], [-1, [-7]]]), -1)
    check("09 nested_max([[], [[]]])", nested_max([[], [[]]]), None)
    check("09 nested_max([])", nested_max([]), None)


def _check_10():
    check("10 count_keys(...)", count_keys({"a": 1, "b": {"c": 2, "d": {"e": 3}}}), 5)
    check("10 count_keys({})", count_keys({}), 0)
    check("10 count_keys({'a': {'b': {}}})", count_keys({"a": {"b": {}}}), 2)


def _check_11():
    data = {"a": {"b": {"c": 1}}, "d": 2}
    check("11 find_path(data, 'c')", find_path(data, "c"), ["a", "b", "c"])
    check("11 find_path(data, 'd')", find_path(data, "d"), ["d"])
    check("11 find_path(data, 'b')", find_path(data, "b"), ["a", "b"])
    check("11 find_path(data, 'x')", find_path(data, "x"), None)


def _check_12():
    check("12 hanoi_moves(1)", hanoi_moves(1, "A", "C", "B"), [("A", "C")])
    check("12 hanoi_moves(2)", hanoi_moves(2, "A", "C", "B"), [("A", "B"), ("A", "C"), ("B", "C")])
    check("12 len(hanoi_moves(3))", len(hanoi_moves(3, "A", "C", "B")), 7)
    check("12 len(hanoi_moves(5))", len(hanoi_moves(5, "A", "C", "B")), 31)


def _check_13():
    check("13 pascal_row(0)", pascal_row(0), [1])
    check("13 pascal_row(1)", pascal_row(1), [1, 1])
    check("13 pascal_row(4)", pascal_row(4), [1, 4, 6, 4, 1])
    check("13 pascal_row(6)", pascal_row(6), [1, 6, 15, 20, 15, 6, 1])


if __name__ == "__main__":
    run_checks([
        _check_01, _check_02, _check_03, _check_04, _check_05, _check_06, _check_07,
        _check_08, _check_09, _check_10, _check_11, _check_12, _check_13,
    ])
