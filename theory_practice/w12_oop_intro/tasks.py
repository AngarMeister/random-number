"""Задания по введению в ООП (12. nädal).

Замени pass своим решением. Docstring методов на английском, как в курсе.
Запусти файл: внизу проверка покажет OK/FAIL по каждому случаю.
"""


class Book:
    """01. Book with a title, an author and a number of pages."""

    def __init__(self, title: str, author: str, pages: int):
        """
        Initialize a book.

        :param title: Title of the book.
        :param author: Author of the book.
        :param pages: Number of pages.
        """
        pass

    def is_long(self) -> bool:
        """
        Check if the book is long.

        :return: True if the book has more than 300 pages.
        """
        pass

    def __str__(self) -> str:
        """
        Return the book as text.

        :return: String in format '"[title]" by [author], [pages] pages'.
        """
        pass


class Counter:
    """02. Counter that remembers its value between calls."""

    def __init__(self, start: int = 0):
        """
        Initialize a counter.

        :param start: Value the counter starts from. reset() returns to this value.
        """
        pass

    def increment(self, step: int = 1) -> None:
        """
        Increase the value by step.

        :param step: How much to add.
        """
        pass

    def reset(self) -> None:
        """Set the value back to the start value."""
        pass

    def get_value(self) -> int:
        """
        Return the current value.

        :return: Current value.
        """
        pass


class Temperature:
    """03. Temperature in Celsius."""

    def __init__(self, celsius: float):
        """
        Initialize a temperature.

        :param celsius: Temperature in degrees Celsius.
        """
        pass

    def to_fahrenheit(self) -> float:
        """
        Convert the temperature to Fahrenheit.

        :return: celsius * 9 / 5 + 32
        """
        pass

    def is_freezing(self) -> bool:
        """
        Check if water freezes at this temperature.

        :return: True if the temperature is 0 or below.
        """
        pass

    def __repr__(self) -> str:
        """
        Return the temperature for a programmer.

        :return: String in format "Temperature([celsius])", for example "Temperature(21.5)".
        """
        pass


class Lamp:
    """04. Lamp that can be switched on and off."""

    def __init__(self):
        """Initialize a lamp that is off and has never been switched."""
        pass

    def toggle(self) -> None:
        """Switch the lamp: off becomes on, on becomes off."""
        pass

    def is_on(self) -> bool:
        """
        Check if the lamp is on.

        :return: True if the lamp is on.
        """
        pass

    def get_switch_count(self) -> int:
        """
        Return how many times the lamp has been toggled.

        :return: Number of toggles.
        """
        pass

    def __str__(self) -> str:
        """
        Return the lamp as text.

        :return: "Lamp is on" or "Lamp is off".
        """
        pass


class Point:
    """05. Point on a plane."""

    def __init__(self, x: int, y: int):
        """
        Initialize a point.

        :param x: X coordinate.
        :param y: Y coordinate.
        """
        pass

    def distance_to(self, other: "Point") -> float:
        """
        Return the distance to another point.

        Use the Pythagorean theorem. The result is rounded to 2 decimals.

        :param other: Another point.
        :return: Distance between the points.
        """
        pass

    def __eq__(self, other) -> bool:
        """
        Compare points by coordinates.

        :param other: Any object.
        :return: True if other is a Point with the same x and y, False otherwise.
        """
        pass

    def __repr__(self) -> str:
        """
        Return the point for a programmer.

        :return: String in format "Point([x], [y])".
        """
        pass


class Student:
    """06. Student that gets a unique id. Ids start from 1 and grow by 1 for every new student."""

    next_id = 1

    def __init__(self, name: str):
        """
        Initialize a student and give it the next free id.

        The class attribute next_id keeps the id for the next student.

        :param name: Name of the student.
        """
        pass

    def __str__(self) -> str:
        """
        Return the student as text.

        :return: String in format "#[id] [name]".
        """
        pass


class Product:
    """07. Product with a name and a price."""

    def __init__(self, name: str, price: float):
        """
        Initialize a product.

        :param name: Name of the product.
        :param price: Price of the product.
        """
        pass


def cheapest(products: list[Product]) -> Product | None:
    """
    07. Return the cheapest product.

    If several products have the same lowest price, return the first of them.

    :param products: List of products.
    :return: Cheapest product or None if the list is empty.
    """
    pass


def names_by_price(products: list[Product]) -> list[str]:
    """
    07. Return the names of the products sorted by price from cheap to expensive.

    Products with the same price are sorted by name alphabetically.

    :param products: List of products.
    :return: List of names.
    """
    pass


class ShoppingList:
    """
    08. ИСПРАВЬ ОШИБКИ. Код ниже написан, но в нём 4 ошибки.

    Найди их, сравнивая docstring и код, и исправь. Не переписывай класс заново.
    """

    items = []

    def __init__(self, owner: str):
        """
        Initialize an empty shopping list.

        :param owner: Name of the owner.
        """
        owner = owner

    def add(self, item: str) -> None:
        """
        Add an item to the end of the list.

        The same item can not be added twice, then nothing happens.

        :param item: Item to add.
        """
        self.items.append(item)

    def count(self) -> int:
        """
        Return the number of items.

        :return: Number of items in the list.
        """
        print(len(self.items))

    def __str__(self) -> str:
        """
        Return the list as text.

        :return: String in format "[owner]: [item1], [item2], ...". Without items: "[owner]: empty".
        """
        if not self.items:
            return f"{self.owner}: empty"
        return f"{self.owner}: {', '.join(self.items)}"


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
    book = Book("Dune", "Frank Herbert", 412)
    short = Book("Animal Farm", "George Orwell", 112)
    check("01 str(book)", str(book), '"Dune" by Frank Herbert, 412 pages')
    check("01 book.is_long()", book.is_long(), True)
    check("01 short.is_long()", short.is_long(), False)
    check("01 300 pages is not long", Book("X", "Y", 300).is_long(), False)


def _check_02():
    counter = Counter()
    counter.increment()
    counter.increment()
    check("02 after 2 increments", counter.get_value(), 2)
    counter.increment(5)
    check("02 after increment(5)", counter.get_value(), 7)
    counter.reset()
    check("02 after reset", counter.get_value(), 0)
    other = Counter(10)
    other.increment()
    check("02 Counter(10) + 1", other.get_value(), 11)
    other.reset()
    check("02 Counter(10) reset", other.get_value(), 10)
    check("02 counters are separate", counter.get_value(), 0)


def _check_03():
    warm = Temperature(21.5)
    check("03 to_fahrenheit 21.5", warm.to_fahrenheit(), 70.7)
    check("03 to_fahrenheit 100", Temperature(100).to_fahrenheit(), 212.0)
    check("03 is_freezing 21.5", warm.is_freezing(), False)
    check("03 is_freezing 0", Temperature(0).is_freezing(), True)
    check("03 repr", repr(warm), "Temperature(21.5)")
    check("03 repr in list", str([Temperature(-3)]), "[Temperature(-3)]")


def _check_04():
    lamp = Lamp()
    check("04 new lamp str", str(lamp), "Lamp is off")
    check("04 new lamp is_on", lamp.is_on(), False)
    lamp.toggle()
    check("04 after toggle", str(lamp), "Lamp is on")
    lamp.toggle()
    lamp.toggle()
    check("04 after 3 toggles is_on", lamp.is_on(), True)
    check("04 switch count", lamp.get_switch_count(), 3)


def _check_05():
    a = Point(0, 0)
    b = Point(3, 4)
    check("05 distance (0,0)-(3,4)", a.distance_to(b), 5.0)
    check("05 distance (1,1)-(2,2)", Point(1, 1).distance_to(Point(2, 2)), 1.41)
    check("05 equal points", Point(1, 2) == Point(1, 2), True)
    check("05 different points", Point(1, 2) == Point(2, 1), False)
    check("05 compare with tuple", Point(1, 2) == (1, 2), False)
    check("05 in list", Point(3, 4) in [a, b], True)
    check("05 repr", repr(b), "Point(3, 4)")


def _check_06():
    Student.next_id = 1
    ann = Student("Ann")
    bob = Student("Bob")
    cid = Student("Cid")
    check("06 first", str(ann), "#1 Ann")
    check("06 second", str(bob), "#2 Bob")
    check("06 third", str(cid), "#3 Cid")
    check("06 next_id", Student.next_id, 4)


def _check_07():
    milk = Product("milk", 1.2)
    bread = Product("bread", 0.9)
    jam = Product("jam", 2.5)
    butter = Product("butter", 0.9)
    products = [milk, bread, jam, butter]
    check("07 cheapest", cheapest(products) is bread, True)
    check("07 cheapest of []", cheapest([]), None)
    check("07 names_by_price", names_by_price(products), ["bread", "butter", "milk", "jam"])
    check("07 list not changed", products == [milk, bread, jam, butter], True)


def _check_08():
    mine = ShoppingList("Mari")
    check("08 empty str", str(mine), "Mari: empty")
    mine.add("milk")
    mine.add("eggs")
    mine.add("milk")
    check("08 str", str(mine), "Mari: milk, eggs")
    check("08 count", mine.count(), 2)
    other = ShoppingList("Juku")
    check("08 other list is empty", str(other), "Juku: empty")


if __name__ == "__main__":
    run_checks([_check_01, _check_02, _check_03, _check_04, _check_05, _check_06, _check_07, _check_08])
