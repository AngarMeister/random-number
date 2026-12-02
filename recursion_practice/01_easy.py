"""Задания 01–10: основы рекурсии.

Замени pass своим решением. В функциях используй рекурсию, без for/while,
comprehensions, генераторов и готовых функций, решающих задачу целиком
(например, sum для суммы, max для максимума, ** для степени).
Срезы разрешены. Исходные списки менять нельзя.
Запусти файл: блок __main__ покажет твой и ожидаемый результаты.
Пока решение не написано, функция возвращает None — это нормально.
"""


def sum_to_n(n: int) -> int:
    """01. Верни сумму целых чисел от 1 до n включительно.

    n >= 0. Для n == 0 верни 0.
    """
    pass


def factorial(n: int) -> int:
    """02. Верни факториал n: произведение чисел от 1 до n.

    n >= 0. Факториал 0 равен 1. math.factorial использовать нельзя.
    """
    pass


def power(base: int, exponent: int) -> int:
    """03. Возведи base в целую неотрицательную степень exponent.

    Любое число в степени 0 даёт 1, в том числе 0 для этой задачи.
    Не используй ** и pow.
    """
    pass


def digit_sum(n: int) -> int:
    """04. Верни сумму цифр неотрицательного целого n.

    Не превращай число в строку. Можно использовать // и %.
    """
    pass


def digit_count(n: int) -> int:
    """05. Верни количество цифр неотрицательного целого n.

    У числа 0 одна цифра. Не превращай число в строку.
    """
    pass


def list_sum(numbers: list) -> int:
    """06. Верни сумму целых чисел в плоском списке; для [] верни 0."""
    pass


def count_value(items: list, target: int) -> int:
    """07. Посчитай вхождения target в плоском списке целых чисел."""
    pass


def contains(items: list, target: int) -> bool:
    """08. Проверь, есть ли target в плоском списке целых чисел.

    Не используй in, count и index для поиска.
    """
    pass


def reverse_text(text: str) -> str:
    """09. Верни строку в обратном порядке.

    Не используй [::-1], reversed или reverse.
    """
    pass


def countdown(n: int) -> list:
    """10. Верни список от n до 0 включительно, n >= 0.

    Например, для 3 верни [3, 2, 1, 0]. Не используй range.
    """
    pass


if __name__ == '__main__':
    # Цикл здесь только запускает примеры; в решениях циклы запрещены.
    cases = [
        (sum_to_n, (5,), 15),
        (sum_to_n, (0,), 0),
        (factorial, (5,), 120),
        (factorial, (0,), 1),
        (power, (3, 4), 81),
        (power, (0, 0), 1),
        (digit_sum, (4027,), 13),
        (digit_sum, (0,), 0),
        (digit_count, (1000,), 4),
        (digit_count, (0,), 1),
        (list_sum, ([2, -3, 7],), 6),
        (list_sum, ([],), 0),
        (count_value, ([2, 1, 2, 2], 2), 3),
        (count_value, ([], 2), 0),
        (contains, ([4, 8, 1], 8), True),
        (contains, ([], 8), False),
        (reverse_text, ('python',), 'nohtyp'),
        (reverse_text, ('',), ''),
        (countdown, (3,), [3, 2, 1, 0]),
        (countdown, (0,), [0]),
    ]
    for function, arguments, expected in cases:
        actual = function(*arguments)
        print(f'{function.__name__}{arguments!r}: {actual!r}; ожидается {expected!r}')
