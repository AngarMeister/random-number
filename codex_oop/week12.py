"""Неделя 12. Классы, методы и состояние экземпляра."""

import unittest


class Lamp:
    """01. Настольная лампа.

    Храни имя в name и состояние в is_on. Изначально лампа выключена.
    """

    def __init__(self, name: str):
        raise NotImplementedError

    def switch(self) -> None:
        """Переключи состояние на противоположное."""
        raise NotImplementedError

    def status(self) -> str:
        """Верни строку вида 'Desk: off' или 'Desk: on' для лампы Desk."""
        raise NotImplementedError


class ScoreBoard:
    """02. Табло результатов. У каждого экземпляра свой список scores."""

    def __init__(self):
        raise NotImplementedError

    def add_score(self, score: int) -> None:
        """Добавь целый результат в конец списка. Повторы разрешены."""
        raise NotImplementedError

    def best_score(self) -> int | None:
        """Верни максимальный результат или None для пустого табло."""
        raise NotImplementedError

    def reset(self) -> None:
        """Очисти результаты этого табло."""
        raise NotImplementedError


class Badge:
    """03. Значок со строковым полем code и целочисленным полем level."""

    def __init__(self, code: str, level: int):
        raise NotImplementedError

    def __str__(self) -> str:
        """Например, для Badge('PY', 2) верни 'PY (level 2)'."""
        raise NotImplementedError

    def __repr__(self) -> str:
        """Для того же объекта верни строку "Badge(code='PY', level=2)"."""
        raise NotImplementedError

    def __eq__(self, other: object):
        """Сравни оба поля с другим Badge. Для других типов верни NotImplemented."""
        raise NotImplementedError


class PracticeTests(unittest.TestCase):
    """Самопроверка."""

    def test_01_lamp(self):
        desk = Lamp("Desk")
        floor = Lamp("Floor")

        self.assertEqual(desk.name, "Desk")
        self.assertFalse(desk.is_on)
        self.assertEqual(desk.status(), "Desk: off")
        self.assertIsNone(desk.switch())
        self.assertTrue(desk.is_on)
        self.assertEqual(desk.status(), "Desk: on")
        self.assertFalse(floor.is_on)
        desk.switch()
        self.assertEqual(desk.status(), "Desk: off")

    def test_02_scoreboard(self):
        red = ScoreBoard()
        blue = ScoreBoard()

        self.assertIsNone(red.best_score())
        self.assertIsNone(red.add_score(-4))
        red.add_score(-8)
        red.add_score(-4)
        self.assertEqual(red.scores, [-4, -8, -4])
        self.assertEqual(red.best_score(), -4)
        self.assertEqual(blue.scores, [])
        blue.add_score(9)
        self.assertIsNone(red.reset())
        self.assertEqual(red.scores, [])
        self.assertIsNone(red.best_score())
        self.assertEqual(blue.best_score(), 9)

    def test_03_badge_display(self):
        badge = Badge("PY", 2)

        self.assertEqual(badge.code, "PY")
        self.assertEqual(badge.level, 2)
        self.assertEqual(str(badge), "PY (level 2)")
        self.assertEqual(repr(badge), "Badge(code='PY', level=2)")
        self.assertEqual(repr([badge]), "[Badge(code='PY', level=2)]")

    def test_03_badge_equality(self):
        badge = Badge("PY", 2)
        same_fields = Badge("PY", 2)

        self.assertIsNot(badge, same_fields)
        self.assertEqual(badge, same_fields)
        self.assertNotEqual(badge, Badge("PY", 3))
        self.assertNotEqual(badge, Badge("SQL", 2))
        self.assertIs(badge.__eq__("PY"), NotImplemented)


if __name__ == "__main__":
    unittest.main(verbosity=2)
