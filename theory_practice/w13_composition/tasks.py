"""Задания по композиции (13. nädal).

Замени pass своим решением. Docstring методов на английском, как в курсе.
Запусти файл: внизу проверка покажет OK/FAIL по каждому случаю.
"""
import json


class Author:
    """01. Author of books. One author object can be shared by several books."""

    def __init__(self, name: str):
        """
        Initialize an author.

        The author has the attribute name.

        :param name: Name of the author.
        """
        pass


class Book:
    """01. Book that keeps a reference to its author."""

    def __init__(self, title: str, author: Author):
        """
        Initialize a book.

        The book has the attributes title and author.
        Keep the given Author object itself, do not create a new one.

        :param title: Title of the book.
        :param author: Author of the book.
        """
        pass

    def get_author_name(self) -> str:
        """
        Return the current name of the author.

        :return: Name of the author.
        """
        pass

    def __str__(self) -> str:
        """
        Return the book as text.

        :return: String in format "[title] ([author name])".
        """
        pass


class Library:
    """02. Library that keeps books."""

    def __init__(self):
        """Initialize a library without books."""
        pass

    def add_book(self, book: Book) -> bool:
        """
        Add a book to the end of the books.

        The same Book object can not be added twice (check with is, not with ==).

        :param book: Book to add.
        :return: True if the book was added, False if it was already in the library.
        """
        pass

    def get_books(self) -> list[Book]:
        """
        Return the books in the order they were added.

        Changing the returned list must not change the library.

        :return: A copy of the list of books.
        """
        pass

    def books_by(self, author_name: str) -> list[Book]:
        """
        Return the books whose author has the given name.

        :param author_name: Name of the author.
        :return: List of books in the order they were added.
        """
        pass

    def remove_book(self, title: str) -> bool:
        """
        Remove the first book with the given title.

        :param title: Title of the book.
        :return: True if a book was removed, False if there was no such book.
        """
        pass


class OrderLine:
    """03. One line of an order. Order lines are created only by an Order."""

    def __init__(self, product: str, price: float, quantity: int):
        """
        Initialize an order line.

        The line has the attributes product, price and quantity.

        :param product: Name of the product.
        :param price: Price of one piece.
        :param quantity: Number of pieces.
        """
        pass

    def total(self) -> float:
        """
        Return the price of the line.

        :return: price * quantity
        """
        pass


class Order:
    """03. Order that creates and keeps its own order lines."""

    def __init__(self, customer: str):
        """
        Initialize an order without lines.

        :param customer: Name of the customer.
        """
        pass

    def add_line(self, product: str, price: float, quantity: int) -> None:
        """
        Add a product to the order.

        If the order already has a line with this product, increase the quantity of that line
        and keep its old price. Otherwise create a new OrderLine and add it to the end.

        :param product: Name of the product.
        :param price: Price of one piece.
        :param quantity: Number of pieces, a positive number.
        """
        pass

    def get_lines(self) -> list[OrderLine]:
        """
        Return the order lines in the order they were added.

        :return: List of order lines.
        """
        pass

    def total(self) -> float:
        """
        Return the price of the whole order rounded to 2 decimals.

        :return: Sum of the totals of all lines.
        """
        pass


class Teacher:
    """04. Teacher who knows the courses that the teacher teaches."""

    def __init__(self, name: str):
        """
        Initialize a teacher without courses.

        :param name: Name of the teacher.
        """
        pass

    def get_course_names(self) -> list[str]:
        """
        Return the names of the courses of the teacher.

        :return: Names in the order the courses were given to the teacher.
        """
        pass


class Course:
    """04. Course that has one teacher or no teacher. The link is kept on both sides."""

    def __init__(self, name: str):
        """
        Initialize a course without a teacher.

        :param name: Name of the course.
        """
        pass

    def set_teacher(self, teacher: Teacher | None) -> None:
        """
        Give the course a new teacher.

        The course is removed from the courses of the old teacher (if there was one)
        and added to the end of the courses of the new teacher.
        If the new teacher is None, the course stays without a teacher.
        If the new teacher is the same as the current one, nothing changes.

        :param teacher: New teacher or None.
        """
        pass

    def get_teacher(self) -> Teacher | None:
        """
        Return the teacher of the course.

        :return: Teacher or None.
        """
        pass


class Pet:
    """05. Pet that can be saved to JSON and loaded back."""

    def __init__(self, name: str, species: str, age: int, vaccines: list[str]):
        """
        Initialize a pet.

        The pet has the attributes name, species, age and vaccines.

        :param name: Name of the pet.
        :param species: For example "cat" or "dog".
        :param age: Age in years.
        :param vaccines: Names of the vaccines the pet has got.
        """
        pass

    def to_dict(self) -> dict:
        """
        Return the pet as a dictionary.

        :return: Dictionary with the keys "name", "species", "age" and "vaccines".
        """
        pass

    def __repr__(self) -> str:
        """
        Return the pet for a programmer.

        :return: String in format "Pet([name], [species], [age])".
        """
        pass


def pet_from_dict(data: dict) -> Pet:
    """
    05. Create a pet from a dictionary that to_dict has made.

    :param data: Dictionary with the keys "name", "species", "age" and "vaccines".
    :return: New Pet object.
    """
    pass


def pets_to_json(pets: list[Pet]) -> str:
    """
    05. Return the pets as a JSON string (a JSON list of pet dictionaries).

    :param pets: List of pets.
    :return: JSON string.
    """
    pass


def pets_from_json(text: str, species: str = "") -> list[Pet]:
    """
    05. Read pets from a JSON string that pets_to_json has made.

    :param text: JSON string.
    :param species: If given, return only the pets of that species.
    :return: List of Pet objects in the same order as in the JSON.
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
    tolkien = Author("J. R. R. Tolkien")
    hobbit = Book("The Hobbit", tolkien)
    rings = Book("The Lord of the Rings", tolkien)
    check("01 str(book)", str(hobbit), "The Hobbit (J. R. R. Tolkien)")
    check("01 same author object", hobbit.author is tolkien, True)
    tolkien.name = "Tolkien"
    check("01 author renamed, book 1 sees it", hobbit.get_author_name(), "Tolkien")
    check("01 author renamed, book 2 sees it", str(rings), "The Lord of the Rings (Tolkien)")


def _check_02():
    orwell = Author("Orwell")
    huxley = Author("Huxley")
    farm = Book("Animal Farm", orwell)
    eighty_four = Book("1984", orwell)
    brave = Book("Brave New World", huxley)
    library = Library()
    check("02 add new", library.add_book(farm), True)
    check("02 add same object again", library.add_book(farm), False)
    library.add_book(eighty_four)
    library.add_book(brave)
    check("02 add equal but different object", library.add_book(Book("1984", orwell)), True)
    books = library.get_books()
    check("02 get_books titles", [str(b) for b in books],
          ["Animal Farm (Orwell)", "1984 (Orwell)", "Brave New World (Huxley)", "1984 (Orwell)"])
    books.clear()
    check("02 get_books returns a copy", len(library.get_books()), 4)
    check("02 books_by Orwell", [b.title for b in library.books_by("Orwell")], ["Animal Farm", "1984", "1984"])
    check("02 books_by nobody", library.books_by("Nobody"), [])
    check("02 remove existing", library.remove_book("1984"), True)
    check("02 only first removed", [b.title for b in library.get_books()],
          ["Animal Farm", "Brave New World", "1984"])
    check("02 remove missing", library.remove_book("Dune"), False)


def _check_03():
    order = Order("Mari")
    check("03 empty total", order.total(), 0)
    order.add_line("apple", 0.4, 5)
    order.add_line("bread", 1.25, 1)
    order.add_line("apple", 0.5, 3)
    lines = order.get_lines()
    check("03 number of lines", len(lines), 2)
    check("03 lines are OrderLine", all(isinstance(line, OrderLine) for line in lines), True)
    check("03 apple quantity merged", lines[0].quantity, 8)
    check("03 apple keeps old price", lines[0].price, 0.4)
    check("03 apple line total", round(lines[0].total(), 2), 3.2)
    check("03 order total", order.total(), 4.45)


def _check_04():
    ann = Teacher("Ann")
    bob = Teacher("Bob")
    python = Course("Python")
    java = Course("Java")
    check("04 no teacher", python.get_teacher(), None)
    python.set_teacher(ann)
    java.set_teacher(ann)
    check("04 ann courses", ann.get_course_names(), ["Python", "Java"])
    check("04 python teacher", python.get_teacher() is ann, True)
    python.set_teacher(bob)
    check("04 ann after change", ann.get_course_names(), ["Java"])
    check("04 bob after change", bob.get_course_names(), ["Python"])
    python.set_teacher(bob)
    check("04 same teacher again", bob.get_course_names(), ["Python"])
    java.set_teacher(None)
    check("04 ann after None", ann.get_course_names(), [])
    check("04 java teacher None", java.get_teacher(), None)


def _check_05():
    muri = Pet("Muri", "cat", 3, ["rabies"])
    rex = Pet("Rex", "dog", 5, ["rabies", "parvo"])
    tom = Pet("Tom", "cat", 1, [])
    check("05 to_dict", muri.to_dict(), {"name": "Muri", "species": "cat", "age": 3, "vaccines": ["rabies"]})
    check("05 from_dict", repr(pet_from_dict(rex.to_dict())), "Pet(Rex, dog, 5)")
    text = pets_to_json([muri, rex, tom])
    check("05 to_json is a string", isinstance(text, str), True)
    check("05 json content", json.loads(text)[1], {"name": "Rex", "species": "dog", "age": 5, "vaccines": ["rabies", "parvo"]})
    loaded = pets_from_json(text)
    check("05 from_json all", repr(loaded), "[Pet(Muri, cat, 3), Pet(Rex, dog, 5), Pet(Tom, cat, 1)]")
    check("05 from_json vaccines", loaded[1].vaccines, ["rabies", "parvo"])
    check("05 from_json cats", repr(pets_from_json(text, "cat")), "[Pet(Muri, cat, 3), Pet(Tom, cat, 1)]")
    check("05 from_json empty", pets_from_json("[]"), [])


if __name__ == "__main__":
    run_checks([_check_01, _check_02, _check_03, _check_04, _check_05])
