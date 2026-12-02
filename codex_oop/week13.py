"""Неделя 13. Композиция, общие объекты и JSON."""

from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest


class Venue:
    """01. Площадка фестиваля с полем name, которое можно менять."""

    def __init__(self, name: str):
        raise NotImplementedError


class Screening:
    """01. Сеанс. Сохрани title, minutes и полученный объект venue."""

    def __init__(self, title: str, minutes: int, venue: Venue):
        raise NotImplementedError

    def label(self) -> str:
        """Верни строку вида 'Orbit @ Hall A (40 min)' с текущим именем площадки."""
        raise NotImplementedError

    def to_dict(self) -> dict:
        """03. Верни словарь с ключами title и minutes."""
        raise NotImplementedError


class Program:
    """02. Программа показов на одной площадке.

    Сохрани переданную площадку в venue. Заведи пустой список screenings.
    Все сеансы одной программы используют этот же объект Venue.
    """

    def __init__(self, venue: Venue):
        raise NotImplementedError

    def add(self, title: str, minutes: int) -> Screening:
        """Создай сеанс, добавь его в конец списка и верни созданный объект."""
        raise NotImplementedError

    def longest(self) -> Screening | None:
        """Верни самый длинный сеанс. При равенстве выбери первый, при пустом списке верни None."""
        raise NotImplementedError

    def to_dict(self) -> dict:
        """03. Собери словарь вида {"venue": "Hall A", "screenings": [...]}.

        Для списка используй Screening.to_dict(). Название общей площадки
        хранится один раз, в ключе venue.
        """
        raise NotImplementedError

    def save(self, filename: str | Path) -> None:
        """03. Запиши результат to_dict() в JSON-файл с кодировкой UTF-8."""
        raise NotImplementedError

    def load(self, filename: str | Path) -> None:
        """03. Замени площадку и сеансы программы данными из JSON-файла.

        Файл имеет формат to_dict(). Создай один новый объект Venue,
        который будут использовать все загруженные сеансы. Сохрани порядок.
        """
        raise NotImplementedError


class PracticeTests(unittest.TestCase):
    """Самопроверка. Для задачи 03 понадобятся решения 01 и 02."""

    def test_01_shared_venue(self):
        hall = Venue("Hall A")
        orbit = Screening("Orbit", 40, hall)
        dawn = Screening("Dawn", 25, hall)
        elsewhere = Screening("Echo", 30, Venue("Hall A"))

        self.assertIs(orbit.venue, hall)
        self.assertEqual(orbit.label(), "Orbit @ Hall A (40 min)")
        hall.name = "Hall B"
        self.assertEqual(orbit.label(), "Orbit @ Hall B (40 min)")
        self.assertEqual(dawn.label(), "Dawn @ Hall B (25 min)")
        self.assertEqual(elsewhere.label(), "Echo @ Hall A (30 min)")

    def test_02_program(self):
        hall = Venue("Hall A")
        program = Program(hall)
        another = Program(hall)

        self.assertIs(program.venue, hall)
        self.assertIsNone(program.longest())
        short = program.add("Dawn", 25)
        first_long = program.add("Orbit", 40)
        second_long = program.add("Echo", 40)
        self.assertEqual(program.screenings, [short, first_long, second_long])
        self.assertIs(first_long.venue, hall)
        self.assertIs(program.longest(), first_long)
        self.assertIsNone(another.longest())

    def test_03_to_dict(self):
        program = Program(Venue("Зал A"))
        screening = program.add("Орбита", 40)

        self.assertEqual(screening.to_dict(), {"title": "Орбита", "minutes": 40})
        self.assertEqual(
            program.to_dict(),
            {"venue": "Зал A", "screenings": [{"title": "Орбита", "minutes": 40}]},
        )

    def test_03_json_round_trip(self):
        original = Program(Venue("Зал A"))
        original.add("Орбита", 40)
        original.add("Рассвет", 25)
        restored = Program(Venue("Старый зал"))
        restored.add("Старый сеанс", 5)

        with TemporaryDirectory() as directory:
            path = Path(directory) / "program.json"
            original.save(path)
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), original.to_dict())
            restored.load(path)

        self.assertEqual(restored.to_dict(), original.to_dict())
        self.assertIsNot(restored.venue, original.venue)
        for screening in restored.screenings:
            self.assertIsInstance(screening, Screening)
            self.assertIs(screening.venue, restored.venue)
        restored.venue.name = "Зал B"
        self.assertEqual(restored.screenings[1].label(), "Рассвет @ Зал B (25 min)")


if __name__ == "__main__":
    unittest.main(verbosity=2)
