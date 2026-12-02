"""Задания 11–13: ещё JSON (как неделя 13, pr04–pr05).

11 — json.dumps и json.loads: JSON как строка, без файла, и список объектов.
12 — load заменяет данные, а merge добавляет данные из файла к тем, что уже есть.
13 — общие объекты: в файле хранятся только названия, а после load одинаковые названия
     должны снова стать одним и тем же объектом.

Замени pass своим решением. Запусти файл: в комментариях справа написано, что должно получиться.
После запуска появятся файлы contacts.json, warehouse.json, delivery.json и school.json — открой их и посмотри.
Решай по порядку, а блоки заданий, до которых ещё не дошёл, закомментируй.
"""

import json


class Contact:
    """11. Contact in a phone book."""

    def __init__(self, name: str, phone: str, tags: list[str]):
        """
        Initialize a contact.

        The contact has the attributes name, phone and tags.

        :param name: Name of the contact.
        :param phone: Phone number.
        :param tags: List of tags, for example ["work", "family"].
        """
        pass

    def __str__(self) -> str:
        """
        Return the contact as text.

        :return: String in format "[name]: [phone]".
        """
        pass

    def to_dict(self) -> dict:
        """
        Return the contact as a dictionary.

        :return: Dictionary in format {"name": [name], "phone": [phone], "tags": [tags]}.
        """
        pass


def contact_from_dict(data: dict) -> Contact:
    """
    Create a new Contact object from a dictionary that Contact.to_dict gives.

    :param data: Dictionary in format {"name": [name], "phone": [phone], "tags": [tags]}.
    :return: New Contact object.
    """
    pass


def contacts_to_json(contacts: list[Contact]) -> str:
    """
    Turn the contacts into a JSON string.

    The JSON is a list with the dictionary of every contact. Use json.dumps without indent.

    :param contacts: List of Contact objects.
    :return: JSON string.
    """
    pass


def contacts_from_json(text: str) -> list[Contact]:
    """
    Create Contact objects from a JSON string that contacts_to_json gives.

    :param text: JSON string.
    :return: List of new Contact objects in the same order as in the JSON.
    """
    pass


def save_contacts(contacts: list[Contact], filename: str) -> None:
    """
    Write the contacts to a JSON file. The content is the same list as in contacts_to_json.

    :param contacts: List of Contact objects.
    :param filename: Name of the JSON file.
    """
    pass


def load_contacts(filename: str, tag: str = "") -> list[Contact]:
    """
    Read contacts from a JSON file that save_contacts wrote.

    If tag is given (not an empty string), return only the contacts that have this tag.

    :param filename: Name of the JSON file.
    :param tag: Tag to filter by, "" means all contacts.
    :return: List of new Contact objects in the same order as in the file.
    """
    pass


class Item:
    """12. Item in a warehouse."""

    def __init__(self, name: str, price: int, quantity: int):
        """
        Initialize an item.

        The item has the attributes name, price and quantity.

        :param name: Name of the item.
        :param price: Price of one piece.
        :param quantity: Number of pieces.
        """
        pass

    def value(self) -> int:
        """
        Return the value of all pieces of the item.

        :return: price * quantity.
        """
        pass

    def __str__(self) -> str:
        """
        Return the item as text.

        :return: String in format "[name] x[quantity] ([price] each)".
        """
        pass


class Warehouse:
    """12. Warehouse that creates and keeps its own Item objects."""

    def __init__(self, name: str):
        """
        Initialize a warehouse without items.

        The warehouse has the attributes name and items (list of Item objects).

        :param name: Name of the warehouse.
        """
        pass

    def find(self, name: str) -> Item | None:
        """
        Find the item with the given name.

        :param name: Name of the item.
        :return: Item object, None if the warehouse has no item with this name.
        """
        pass

    def add(self, name: str, price: int, quantity: int) -> Item:
        """
        Add pieces of an item to the warehouse.

        If the warehouse already has an item with this name, the quantity is added to it
        and its price becomes the given price. Otherwise a new Item is added to the end of the items.

        :param name: Name of the item.
        :param price: Price of one piece.
        :param quantity: Number of pieces.
        :return: The Item object that got the pieces.
        """
        pass

    def total_value(self) -> int:
        """
        Return the value of all items.

        :return: Sum of the values of the items, 0 for a warehouse without items.
        """
        pass

    def save(self, filename: str) -> None:
        """
        Write the warehouse to a JSON file.

        The content of the file is a dictionary in format
        {"name": [name], "items": [{"name": ..., "price": ..., "quantity": ...}, ...]}.

        :param filename: Name of the JSON file.
        """
        pass

    def load(self, filename: str) -> None:
        """
        Read the warehouse from a JSON file that save wrote.

        The name and the items that the warehouse had before are replaced by the ones from the file.

        :param filename: Name of the JSON file.
        """
        pass

    def merge(self, filename: str) -> int:
        """
        Add the items from a JSON file that save wrote to the items that the warehouse already has.

        Every item from the file is added in the same way as in add.
        The name of this warehouse does not change.

        :param filename: Name of the JSON file.
        :return: How many new Item objects were created.
        """
        pass


class Course:
    """13. Course in a school."""

    def __init__(self, name: str, credits: int):
        """
        Initialize a course.

        :param name: Name of the course.
        :param credits: Number of credits.
        """
        pass


class Student:
    """13. Student who takes courses. Several students can have the same Course object."""

    def __init__(self, name: str):
        """
        Initialize a student without courses.

        The student has the attributes name and courses (list of Course objects).

        :param name: Name of the student.
        """
        pass

    def enroll(self, course: Course) -> bool:
        """
        Add the course to the end of the student's courses.

        The student keeps the given Course object.
        The course is not added if the student already has this Course object.

        :param course: Course object.
        :return: True if the course was added, False otherwise.
        """
        pass

    def total_credits(self) -> int:
        """
        Return the credits of all courses of the student.

        :return: Sum of the credits, 0 for a student without courses.
        """
        pass

    def __str__(self) -> str:
        """
        Return the student as text.

        :return: String in format "[name]: [course 1], [course 2], ..." or "[name]: no courses".
        """
        pass


class School:
    """13. School that creates and keeps its own Course and Student objects."""

    def __init__(self):
        """
        Initialize a school without courses and students.

        The school has the attributes courses and students (lists).
        """
        pass

    def add_course(self, name: str, credits: int) -> Course:
        """
        Create a new course and add it to the end of the school's courses.

        :param name: Name of the course. The names of the courses are different.
        :param credits: Number of credits.
        :return: The new Course object.
        """
        pass

    def add_student(self, name: str) -> Student:
        """
        Create a new student and add it to the end of the school's students.

        :param name: Name of the student.
        :return: The new Student object.
        """
        pass

    def students_in(self, course: Course) -> list[Student]:
        """
        Find the students who have this Course object.

        :param course: Course object.
        :return: List of Student objects in the same order as the school's students.
        """
        pass

    def save(self, filename: str) -> None:
        """
        Write the school to a JSON file.

        The students do not store whole courses, only the names of their courses:
        {"courses": [{"name": ..., "credits": ...}, ...], "students": [{"name": ..., "courses": [names]}, ...]}.

        :param filename: Name of the JSON file.
        """
        pass

    def load(self, filename: str) -> None:
        """
        Read the school from a JSON file that save wrote.

        The courses and students that the school had before are replaced by the ones from the file.
        Every course of the file becomes exactly one new Course object.
        The students get these Course objects: if two students take the same course,
        both of them must have the same Course object again, like before saving.

        :param filename: Name of the JSON file.
        """
        pass


if __name__ == "__main__":
    # --- 11. Contacts and JSON strings ---
    contacts = [
        Contact("Mari", "5551234", ["work", "family"]),
        Contact("Jaan", "5559876", []),
        Contact("Liis", "5554444", ["work"]),
    ]
    print(contacts[0].to_dict())  # {'name': 'Mari', 'phone': '5551234', 'tags': ['work', 'family']}
    print(contact_from_dict({"name": "Ott", "phone": "123", "tags": []}))  # Ott: 123
    text = contacts_to_json(contacts[:2])
    print(type(text).__name__)  # str
    print(text[:37])  # [{"name": "Mari", "phone": "5551234",
    print(json.loads(text)[1])  # {'name': 'Jaan', 'phone': '5559876', 'tags': []}
    again = contacts_from_json(text)
    print(len(again))  # 2
    print(again[1])  # Jaan: 5559876
    print(again[0] is contacts[0])  # False (new objects were created)
    save_contacts(contacts, "contacts.json")  # creates the file contacts.json
    for contact in load_contacts("contacts.json", "work"):
        print(contact)
    # Mari: 5551234
    # Liis: 5554444
    print(len(load_contacts("contacts.json")))  # 3
    print(load_contacts("contacts.json", "school"))  # []

    # --- 12. Warehouse: load and merge ---
    tallinn = Warehouse("Tallinn")
    tallinn.add("chair", 20, 10)
    tallinn.add("table", 100, 2)
    print(tallinn.add("chair", 25, 5))  # chair x15 (25 each)
    print(len(tallinn.items))  # 2
    print(tallinn.find("lamp"))  # None
    print(tallinn.total_value())  # 575
    tallinn.save("warehouse.json")

    tartu = Warehouse("Tartu")
    tartu.add("lamp", 15, 4)
    tartu.save("delivery.json")
    tartu.load("warehouse.json")
    print(tartu.name)  # Tallinn
    print(len(tartu.items))  # 2 (the lamp is gone, load replaces everything)
    print(tartu.find("lamp"))  # None
    print(tartu.items[0] is tallinn.items[0])  # False

    print(tallinn.merge("delivery.json"))  # 1 (lamp is new)
    print(tallinn.merge("warehouse.json"))  # 0 (chair and table already exist)
    print(tallinn.name)  # Tallinn
    for item in tallinn.items:
        print(item)
    # chair x30 (25 each)
    # table x4 (100 each)
    # lamp x4 (15 each)
    print(tallinn.total_value())  # 1210

    # --- 13. School: shared objects through JSON ---
    school = School()
    python = school.add_course("Python", 6)
    maths = school.add_course("Maths", 3)
    school.add_course("Art", 2)
    ann = school.add_student("Ann")
    ben = school.add_student("Ben")
    school.add_student("Cleo")
    print(ann.enroll(python))  # True
    print(ann.enroll(python))  # False
    ann.enroll(maths)
    ben.enroll(python)
    print(ann)  # Ann: Python, Maths
    print(school.students[2])  # Cleo: no courses
    print(ann.total_credits())  # 9
    print([student.name for student in school.students_in(python)])  # ['Ann', 'Ben']
    school.save("school.json")  # look at the file: the students have only the names of their courses

    loaded = School()
    loaded.add_course("Old", 1)
    loaded.load("school.json")
    print(len(loaded.courses), len(loaded.students))  # 3 3
    new_ann, new_ben = loaded.students[0], loaded.students[1]
    print(new_ann)  # Ann: Python, Maths
    print(new_ann.courses[0] is python)  # False (new objects were created)
    print(new_ann.courses[0] is new_ben.courses[0])  # True (Ann and Ben have the same Course object again)
    print(new_ann.courses[0] is loaded.courses[0])  # True
    loaded.courses[0].name = "Python 2"
    print(new_ben)  # Ben: Python 2
    print([student.name for student in loaded.students_in(loaded.courses[0])])  # ['Ann', 'Ben']
    print(loaded.students_in(loaded.courses[2]))  # []
