"""Задания по ООП с несколькими классами (14. nädal).

Наследование, полиморфизм, свои исключения, инкапсуляция.
Замени pass своим решением. Docstring методов на английском, как в курсе.
Где написано "Inherits from X", допиши родителя в строку class.
Запусти файл: внизу проверка покажет OK/FAIL по каждому случаю.
"""
import math


class Shape:
    """01. Base class of all shapes."""

    def area(self) -> float:
        """
        Return the area of the shape.

        The base class does not know how to count the area:
        raise NotImplementedError. Subclasses override this method.
        """
        pass

    def describe(self) -> str:
        """
        Return the shape as text.

        Written once here and works for every subclass.
        Use the name of the class of the object (type(self).__name__) and its area.

        :return: String in format "[class name] with area [area with 2 decimals]",
            for example "Circle with area 3.14".
        """
        pass


class Circle:
    """01. Circle. Inherits from Shape."""

    def __init__(self, radius: float):
        """
        Initialize a circle.

        :param radius: Radius of the circle.
        """
        pass

    def area(self) -> float:
        """
        Return the area of the circle.

        :return: math.pi * radius ** 2
        """
        pass


class Rectangle:
    """01. Rectangle. Inherits from Shape."""

    def __init__(self, width: float, height: float):
        """
        Initialize a rectangle.

        :param width: Width of the rectangle.
        :param height: Height of the rectangle.
        """
        pass

    def area(self) -> float:
        """
        Return the area of the rectangle.

        :return: width * height
        """
        pass


class Square:
    """
    01. Square. Inherits from Rectangle.

    Write only __init__: the area comes from Rectangle.
    """

    def __init__(self, side: float):
        """
        Initialize a square with the constructor of Rectangle.

        :param side: Side of the square.
        """
        pass


def total_area(shapes: list[Shape]) -> float:
    """
    02. Return the sum of the areas of the shapes rounded to 2 decimals.

    Do not check the type of the shapes: every shape knows its own area.

    :param shapes: List of shapes.
    :return: Sum of the areas.
    """
    pass


def largest(shapes: list[Shape]) -> Shape | None:
    """
    02. Return the shape with the largest area.

    :param shapes: List of shapes.
    :return: The shape or None if the list is empty.
    """
    pass


def count_rectangles(shapes: list[Shape]) -> int:
    """
    02. Count the shapes that are rectangles. A square is also a rectangle.

    :param shapes: List of shapes.
    :return: Number of rectangles.
    """
    pass


class Employee:
    """03. Employee with a monthly salary."""

    def __init__(self, name: str, salary: int):
        """
        Initialize an employee.

        :param name: Name of the employee.
        :param salary: Monthly salary.
        """
        pass

    def yearly_pay(self) -> int:
        """
        Return the pay for a year.

        :return: 12 monthly salaries.
        """
        pass

    def __str__(self) -> str:
        """
        Return the employee as text.

        :return: String in format "[name] ([yearly pay])".
        """
        pass


class Manager:
    """
    03. Manager who gets a bonus once a year. Inherits from Employee.

    Do not copy the code of Employee: use super().
    """

    def __init__(self, name: str, salary: int, bonus: int):
        """
        Initialize a manager.

        :param name: Name of the manager.
        :param salary: Monthly salary.
        :param bonus: Bonus for a year.
        """
        pass

    def yearly_pay(self) -> int:
        """
        Return the pay for a year.

        :return: The yearly pay of an employee plus the bonus.
        """
        pass

    def __str__(self) -> str:
        """
        Return the manager as text.

        :return: Text of an employee with " - manager" at the end, for example "Ann (65000) - manager".
        """
        pass


class InventoryError(Exception):
    """04. Base error of the inventory. Inherits from Exception."""


class UnknownItemError:
    """04. The inventory has no such item. Inherits from InventoryError."""


class OutOfStockError:
    """04. The inventory has too few pieces of the item. Inherits from InventoryError."""


class Inventory:
    """04. Inventory that keeps the number of pieces of every item."""

    def __init__(self):
        """Initialize an empty inventory."""
        pass

    def add(self, name: str, quantity: int) -> None:
        """
        Add pieces of an item.

        :param name: Name of the item.
        :param quantity: Number of pieces to add.
        :raises ValueError: If quantity is 0 or smaller.
        """
        pass

    def remove(self, name: str, quantity: int) -> None:
        """
        Remove pieces of an item. If the last piece is removed, the item disappears from the inventory.

        Nothing changes if an error is raised.

        :param name: Name of the item.
        :param quantity: Number of pieces to remove.
        :raises UnknownItemError: If the inventory has no such item. Message: "Unknown item: [name]".
        :raises OutOfStockError: If there are fewer pieces than quantity. Message: "Only [count] [name] left".
        """
        pass

    def get_count(self, name: str) -> int:
        """
        Return the number of pieces of an item.

        :param name: Name of the item.
        :return: Number of pieces, 0 if there is no such item.
        """
        pass


def try_remove(inventory: Inventory, name: str, quantity: int) -> str:
    """
    04. Try to remove pieces and describe what happened.

    Catch the errors of the inventory here (and only them).

    :return: "ok" if the pieces were removed, otherwise the message of the error.
    """
    pass


class Thermostat:
    """05. Thermostat whose target temperature is kept between 10 and 30. Use @property."""

    def __init__(self, target: int):
        """
        Initialize a thermostat.

        The value goes through the setter, so the check works here too.

        :param target: Target temperature.
        :raises ValueError: If target is not between 10 and 30 (both included).
        """
        pass

    # Напиши здесь свойство target: геттер с @property и сеттер с @target.setter.
    # Значение храни в приватном атрибуте с двумя подчёркиваниями.


class Vehicle:
    """06. Vehicle that counts its mileage. The mileage is private: self.__mileage."""

    def __init__(self):
        """Initialize a vehicle with mileage 0."""
        pass

    def drive(self, km: int) -> None:
        """
        Drive a distance.

        :param km: Distance in kilometres.
        :raises ValueError: If km is negative.
        """
        pass

    def get_mileage(self) -> int:
        """
        Return the mileage.

        :return: Kilometres driven in total.
        """
        pass


class Truck:
    """
    06. Truck that also counts the cargo it has carried. Inherits from Vehicle.

    Внимание: self.__mileage из Vehicle здесь недоступен (name mangling).
    Пробег меняй только через методы родителя.
    """

    def __init__(self):
        """Initialize a truck with mileage 0 and no cargo carried."""
        pass

    def deliver(self, km: int, tons: int) -> None:
        """
        Drive a distance with cargo.

        The distance is added to the mileage and tons * km to the cargo work.

        :param km: Distance in kilometres.
        :param tons: Weight of the cargo.
        """
        pass

    def get_cargo_work(self) -> int:
        """
        Return the cargo work.

        :return: Sum of tons * km of all deliveries.
        """
        pass


class Account:
    """
    07. ИСПРАВЬ ОШИБКИ. В Account и SavingsAccount вместе 5 ошибок.

    Найди их, сравнивая docstring, код и проверку внизу. Не переписывай классы заново.
    """

    def __init__(self, owner: str):
        """
        Initialize an empty account.

        :param owner: Name of the owner.
        """
        self.__owner = owner
        self.__balance = 0

    def get_owner(self) -> str:
        """Return the owner."""
        return self.__owner

    def get_balance(self) -> int:
        """Return the balance."""
        return self.__balance

    def deposit(self, amount: int) -> None:
        """
        Add money.

        :raises ValueError: If amount is 0 or smaller.
        """
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

    def withdraw(self, amount: int) -> None:
        """
        Take money out.

        :raises ValueError: If the balance is smaller than amount.
        """
        try:
            self.__balance -= amount
        except ValueError:
            print("Not enough money")


class SavingsAccount(Account):
    """Account that adds interest. Inherits from Account."""

    def __init__(self, owner: str, rate: float):
        """
        Initialize an empty savings account.

        :param owner: Name of the owner.
        :param rate: Interest rate, for example 0.05 for 5%.
        """
        self.__rate = rate

    def add_interest(self) -> None:
        """Add balance * rate rounded down to a whole number to the balance."""
        self.__balance += int(self.__balance * self.__rate)

    def __str__(self) -> str:
        """Return text in format "[owner]: [balance]"."""
        print(f"{self.get_owner()}: {self.get_balance()}")


def is_account(value) -> bool:
    """
    07. Check if the value is an account. A savings account is also an account.

    :return: True for Account and its subclasses.
    """
    return type(value) == Account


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


def raised(func, *args) -> str:
    """Call func and return the name of the exception it raised, or "nothing"."""
    try:
        func(*args)
    except Exception as error:
        return type(error).__name__
    return "nothing"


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
    check("01 Shape().area() raises", raised(Shape().area), "NotImplementedError")
    check("01 Circle is a Shape", isinstance(Circle(1), Shape), True)
    check("01 Square is a Rectangle", isinstance(Square(1), Rectangle), True)
    check("01 circle area", round(Circle(1).area(), 5), 3.14159)
    check("01 rectangle area", Rectangle(2, 3).area(), 6)
    check("01 square area", Square(4).area(), 16)
    check("01 Square has no own area", "area" in Square.__dict__, False)
    check("01 describe circle", Circle(1).describe(), "Circle with area 3.14")
    check("01 describe square", Square(2).describe(), "Square with area 4.00")


def _check_02():
    shapes = [Circle(1), Rectangle(2, 3), Square(2)]
    check("02 total_area", total_area(shapes), 13.14)
    check("02 total_area []", total_area([]), 0)
    check("02 largest", largest(shapes) is shapes[1], True)
    check("02 largest []", largest([]), None)
    check("02 count_rectangles", count_rectangles(shapes), 2)


def _check_03():
    ann = Manager("Ann", 5000, 5000)
    bob = Employee("Bob", 3000)
    check("03 Manager is Employee", isinstance(ann, Employee), True)
    check("03 employee pay", bob.yearly_pay(), 36000)
    check("03 manager pay", ann.yearly_pay(), 65000)
    check("03 employee str", str(bob), "Bob (36000)")
    check("03 manager str", str(ann), "Ann (65000) - manager")
    check("03 polymorphism", sum(person.yearly_pay() for person in [ann, bob]), 101000)


def _check_04():
    check("04 OutOfStockError is InventoryError", issubclass(OutOfStockError, InventoryError), True)
    check("04 UnknownItemError is InventoryError", issubclass(UnknownItemError, InventoryError), True)
    stock = Inventory()
    stock.add("apple", 5)
    stock.add("apple", 2)
    check("04 count after adds", stock.get_count("apple"), 7)
    check("04 add 0 raises", raised(stock.add, "pear", 0), "ValueError")
    check("04 count of missing", stock.get_count("pear"), 0)
    check("04 remove unknown raises", raised(stock.remove, "pear", 1), "UnknownItemError")
    check("04 remove too many raises", raised(stock.remove, "apple", 10), "OutOfStockError")
    check("04 nothing changed", stock.get_count("apple"), 7)
    check("04 try_remove ok", try_remove(stock, "apple", 3), "ok")
    check("04 try_remove too many", try_remove(stock, "apple", 10), "Only 4 apple left")
    check("04 try_remove unknown", try_remove(stock, "kiwi", 1), "Unknown item: kiwi")
    stock.remove("apple", 4)
    check("04 last piece removed", try_remove(stock, "apple", 1), "Unknown item: apple")


def _check_05():
    thermostat = Thermostat(20)
    check("05 target", thermostat.target, 20)
    thermostat.target = 30
    check("05 set target 30", thermostat.target, 30)
    check("05 set target 31 raises", raised(setattr, thermostat, "target", 31), "ValueError")
    check("05 target unchanged", thermostat.target, 30)
    check("05 init 5 raises", raised(Thermostat, 5), "ValueError")
    check("05 target is a property", isinstance(Thermostat.__dict__.get("target"), property), True)


def _check_06():
    truck = Truck()
    check("06 Truck is Vehicle", isinstance(truck, Vehicle), True)
    truck.drive(100)
    truck.deliver(50, 3)
    truck.deliver(20, 10)
    check("06 mileage", truck.get_mileage(), 170)
    check("06 cargo work", truck.get_cargo_work(), 350)
    check("06 negative km", raised(truck.deliver, -5, 1), "ValueError")
    check("06 cargo unchanged after error", truck.get_cargo_work(), 350)


def _check_07():
    savings = SavingsAccount("Mari", 0.05)
    savings.deposit(1000)
    check("07 balance", savings.get_balance(), 1000)
    savings.add_interest()
    check("07 interest", savings.get_balance(), 1050)
    check("07 str", str(savings), "Mari: 1050")
    check("07 withdraw too much", raised(savings.withdraw, 5000), "ValueError")
    check("07 balance after failed withdraw", savings.get_balance(), 1050)
    check("07 is_account(Account)", is_account(Account("Juku")), True)
    check("07 is_account(SavingsAccount)", is_account(savings), True)
    check("07 is_account(str)", is_account("Mari"), False)


if __name__ == "__main__":
    run_checks([_check_01, _check_02, _check_03, _check_04, _check_05, _check_06, _check_07])
