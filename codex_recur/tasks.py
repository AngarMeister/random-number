"""Неделя 10. Условия задач и проверки для запуска напрямую."""

import unittest


def count_halvings(n: int) -> int:
    """01. Сколько раз нужно выполнить n // 2, чтобы получить 0?

    n — целое число от 0, входы небольшие. Реши рекурсивно.
    Например, 5 → 2 → 1 → 0 даёт 3 шага.
    """
    raise NotImplementedError


def count_halvings_loop(n: int) -> int:
    """02. Реши задачу 01 через while и счётчик шагов."""
    raise NotImplementedError


def alternating_sum(numbers: list[int]) -> int:
    """03. Вычисли a - b + c - d + ... для элементов по порядку.

    Для пустого списка верни 0. Реши рекурсивно. Срезы разрешены.
    Например, alternating_sum([7, 2, 4, 1]) возвращает 8.
    """
    raise NotImplementedError


def has_adjacent_pair(text: str, first: str, second: str) -> bool:
    """04. Есть ли first и сразу за ним second в строке text?

    first и second — по одному символу. Учитывай регистр.
    Реши рекурсивно, проверяя одну соседнюю пару за вызов.
    Например, в 'шалаш' есть пара 'л', 'а', а пары 'ш', 'ш' нет.
    """
    raise NotImplementedError


# Узел оглавления — словарь вида {"title": "Введение", "children": []}.
# В children лежит список таких же узлов. На одном уровне можно использовать
# for. Обработку дочернего списка сделай рекурсивным вызовом.


def outline_titles(nodes: list[dict], level: int = 0) -> list[str]:
    """05. Построй список строк оглавления в порядке обхода.

    Сначала заголовок узла, потом все его потомки, затем следующий узел.
    Перед заголовком ставь два пробела за каждый уровень.
    level — начальный уровень от 0. Для пустого списка верни [].
    """
    raise NotImplementedError


def leaf_paths(nodes: list[dict]) -> list[str]:
    """06. Собери полные пути заголовков без потомков.

    Соединяй заголовки через ' / '. Порядок такой же, как в задаче 05.
    Узел без потомков на верхнем уровне даёт путь из одного заголовка.
    Например, для 'Глава' → 'Тема' результатом будет ['Глава / Тема'].
    """
    raise NotImplementedError


class PracticeTests(unittest.TestCase):
    """Самопроверка. Каждый метод запускает одно задание."""

    def setUp(self):
        self.outline = [
            {"title": "Введение", "children": []},
            {
                "title": "Глава",
                "children": [
                    {
                        "title": "Тема",
                        "children": [{"title": "Пример", "children": []}],
                    },
                    {"title": "Вопросы", "children": []},
                ],
            },
            {"title": "Итоги", "children": []},
        ]

    def test_01_halvings(self):
        for n, expected in [(0, 0), (1, 1), (5, 3), (8, 4)]:
            self.assertEqual(count_halvings(n), expected, msg=f"n={n}")

    def test_02_halvings_loop(self):
        for n, expected in [(0, 0), (1, 1), (5, 3), (8, 4)]:
            self.assertEqual(count_halvings_loop(n), expected, msg=f"n={n}")

    def test_03_alternating_sum(self):
        for numbers, expected in [([], 0), ([7], 7), ([7, 2, 4, 1], 8), ([-3, -5], 2)]:
            self.assertEqual(alternating_sum(numbers), expected, msg=f"numbers={numbers}")

    def test_04_adjacent_pair(self):
        self.assertTrue(has_adjacent_pair("шалаш", "л", "а"))
        self.assertTrue(has_adjacent_pair("aa", "a", "a"))
        self.assertFalse(has_adjacent_pair("шалаш", "ш", "ш"))
        self.assertFalse(has_adjacent_pair("Aa", "a", "a"))
        self.assertFalse(has_adjacent_pair("", "a", "b"))

    def test_05_outline_titles(self):
        self.assertEqual(
            outline_titles(self.outline),
            ["Введение", "Глава", "  Тема", "    Пример", "  Вопросы", "Итоги"],
        )
        self.assertEqual(outline_titles([], 1), [])
        self.assertEqual(outline_titles(self.outline[:1], 2), ["    Введение"])

    def test_06_leaf_paths(self):
        self.assertEqual(
            leaf_paths(self.outline),
            ["Введение", "Глава / Тема / Пример", "Глава / Вопросы", "Итоги"],
        )
        self.assertEqual(leaf_paths([]), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
