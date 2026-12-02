"""Задание 08: гостиница (как EX 13 с постаматом, но сложнее).

Гостиница сама создаёт свои комнаты (композиция), а гости — общие объекты,
которые живут и вне гостиницы (их телефон может поменяться).
Подумай, где удобнее хранить гостя и ночи: в комнате или в гостинице.

Замени pass своим решением. Запусти файл: в комментариях справа написано, что должно получиться.
"""


class Guest:
    """08. Guest of a hotel."""

    def __init__(self, name: str, phone: str):
        """
        Initialize a guest.

        :param name: Name of the guest.
        :param phone: Phone number of the guest.
        """
        pass

    def __str__(self) -> str:
        """
        Return the guest as text.

        :return: String in format "[name] ([phone])".
        """
        pass


class Room:
    """08. Hotel room. One room holds one guest (with the people who travel together with the guest)."""

    def __init__(self, number: int, beds: int):
        """
        Initialize a free room.

        The room has the attributes number, beds, guest and nights.
        A free room has the guest None and 0 nights.

        :param number: Number of the room.
        :param beds: Number of beds in the room.
        """
        pass

    def is_free(self) -> bool:
        """
        Check if the room is free.

        :return: True if the room has no guest, False otherwise.
        """
        pass

    def __str__(self) -> str:
        """
        Return the room as text.

        :return: String in format "Room [number] ([beds] beds): free" or "Room [number] ([beds] beds): [guest]".
        """
        pass


class Hotel:
    """08. Hotel with numbered rooms."""

    def __init__(self, name: str, beds: list[int]):
        """
        Initialize a hotel where all rooms are free.

        The hotel has the attributes name and rooms. The hotel creates its own Room objects:
        one room for every number in beds, in the same order. The rooms have numbers 1, 2, 3, ...
        For example, beds [2, 1] gives Room 1 with 2 beds and Room 2 with 1 bed.

        :param name: Name of the hotel.
        :param beds: Number of beds of every room, at least one room.
        """
        pass

    def check_in(self, guest: Guest, people: int) -> int:
        """
        Put the guest into a free room that has enough beds for the people.

        From the free rooms that have at least as many beds as people, choose the room with the fewest beds.
        If several such rooms have the same number of beds, choose the one with the smallest number.
        The nights of the room start from 0.
        The guest is not checked in if this Guest object is already in the hotel,
        people is 0 or less, or no free room has enough beds.

        :param guest: Guest object.
        :param people: How many people stay in the room.
        :return: Number of the room, 0 if the guest was not checked in.
        """
        pass

    def check_out(self, number: int) -> Guest | None:
        """
        Take the guest out of the room. The room is free after that and its nights are 0.

        :param number: Number of the room.
        :return: Guest object that was in the room, None if the room is free or there is no such room.
        """
        pass

    def room_of(self, guest: Guest) -> int:
        """
        Find the room of the guest.

        :param guest: Guest object.
        :return: Number of the room where this Guest object is, 0 if the guest is not in the hotel.
        """
        pass

    def next_night(self) -> None:
        """Add one night to every room that has a guest."""
        pass

    def bill(self, number: int, price_per_bed: int) -> int:
        """
        Calculate how much the guest of the room has to pay so far.

        The guest pays for every bed of the room for every night.

        :param number: Number of the room.
        :param price_per_bed: Price of one bed for one night.
        :return: nights * beds * price_per_bed, 0 if the room is free or there is no such room.
        """
        pass

    def move(self, guest: Guest, people: int) -> int:
        """
        Move the guest to another room.

        The new room is chosen in the same way as in check_in, but the guest's current room is not used.
        The nights continue: the new room gets the nights of the old room. The old room is free after that.
        The guest is not moved if the guest is not in the hotel, people is 0 or less,
        or no other free room has enough beds. Then nothing changes.

        :param guest: Guest object.
        :param people: How many people stay in the new room.
        :return: Number of the new room, 0 if the guest was not moved.
        """
        pass

    def long_stays(self, min_nights: int) -> list[Guest]:
        """
        Find the guests who have stayed at least min_nights nights.

        :param min_nights: Smallest number of nights.
        :return: List of Guest objects in the order of their room numbers.
        """
        pass

    def __str__(self) -> str:
        """
        Return the hotel as text.

        :return: String in format "[name]: [occupied rooms]/[all rooms] rooms occupied".
        """
        pass


if __name__ == "__main__":
    mari = Guest("Mari", "5551234")
    jaan = Guest("Jaan", "5559876")
    liis = Guest("Liis", "5554444")
    kalev = Guest("Kalev", "5550001")

    hotel = Hotel("Old Town Inn", [2, 1, 4, 2])
    print(hotel)  # Old Town Inn: 0/4 rooms occupied
    print(hotel.rooms[2])  # Room 3 (4 beds): free
    print(hotel.rooms[0].is_free())  # True

    print(hotel.check_in(mari, 1))  # 2 (the free room with the fewest beds that fits)
    print(hotel.check_in(jaan, 1))  # 1 (rooms 1 and 4 have 2 beds, room 1 has the smaller number)
    print(hotel.check_in(mari, 2))  # 0 (Mari is already in the hotel)
    print(hotel.check_in(liis, 3))  # 3
    print(hotel.check_in(kalev, 5))  # 0 (no room fits)
    print(hotel.check_in(kalev, 0))  # 0
    print(hotel.room_of(liis))  # 3
    print(hotel.room_of(kalev))  # 0
    print(hotel)  # Old Town Inn: 3/4 rooms occupied

    hotel.next_night()
    hotel.next_night()
    print(hotel.bill(3, 20))  # 160 (2 nights * 4 beds * 20)
    print(hotel.bill(4, 20))  # 0 (room 4 is free)
    print(hotel.bill(7, 20))  # 0 (no such room)

    print(hotel.move(jaan, 2))  # 4 (room 1 is Jaan's current room, so it is not used)
    print(hotel.rooms[0])  # Room 1 (2 beds): free
    print(hotel.rooms[3])  # Room 4 (2 beds): Jaan (5559876)
    print(hotel.bill(4, 20))  # 80 (the nights continue after moving)
    print(hotel.move(liis, 4))  # 0 (no other free room fits)
    print(hotel.room_of(liis))  # 3
    print(hotel.move(kalev, 1))  # 0 (Kalev is not in the hotel)

    hotel.next_night()
    print(hotel.check_in(kalev, 2))  # 1
    jaan.phone = "5550000"
    print(hotel.rooms[3])  # Room 4 (2 beds): Jaan (5550000)
    for guest in hotel.long_stays(3):
        print(guest)
    # Mari (5551234)
    # Liis (5554444)
    # Jaan (5550000)
    print(hotel.long_stays(4))  # []

    print(hotel.check_out(2))  # Mari (5551234)
    print(hotel.check_out(2))  # None (the room is free)
    print(hotel.check_out(9))  # None (no such room)
    print(hotel.check_in(mari, 1))  # 2
    print(hotel.rooms[1].nights)  # 0 (the nights start from 0 again)
    print(hotel)  # Old Town Inn: 4/4 rooms occupied
