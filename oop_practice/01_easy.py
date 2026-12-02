"""Задания 01–04: классы, методы, __str__, __repr__, __eq__ и состояние объекта (как неделя 12).

Замени pass своим решением. Методы с пометкой "Don't change this method." менять не нужно.
Запусти файл: блок __main__ печатает результаты, а в комментариях справа написано, что должно получиться.
Пока задание не решено, программа может упасть на его блоке в __main__ — это нормально.
Решай по порядку, а блоки заданий, до которых ещё не дошёл, закомментируй.
"""


class Plant:
    """01. Plant that needs water."""

    def __init__(self, name: str, max_water: int):
        """
        Initialize a plant without water.

        The plant has the attributes name, max_water and water. A new plant has 0 water.

        :param name: Name of the plant.
        :param max_water: The most water that the plant can hold, at least 1.
        """
        pass

    def add_water(self, amount: int) -> int:
        """
        Water the plant.

        The water of the plant can not get bigger than max_water, the extra water is wasted.
        An amount of 0 or less does not change anything.

        :param amount: How much water is poured.
        :return: How much of the poured water was wasted, 0 if the amount is 0 or less.
        """
        pass

    def new_day(self) -> None:
        """Make the plant use 2 units of water. The water can not go below 0."""
        pass

    def is_thirsty(self) -> bool:
        """
        Check if the plant needs water.

        :return: True if the plant has less than half of max_water, False otherwise.
        """
        pass

    def __str__(self) -> str:
        """
        Return the plant as text.

        :return: String in format "[name]: [water]/[max_water]".
        """
        pass


class Ticket:
    """02. Concert ticket."""

    def __init__(self, artist: str, seat: str, price: float):
        """
        Initialize a ticket.

        The ticket has the attributes artist, seat and price.

        :param artist: Name of the artist.
        :param seat: Seat code, for example "A12".
        :param price: Price in euros.
        """
        pass

    def __repr__(self) -> str:
        """
        Return the ticket as a developer sees it.

        :return: String in format "Ticket('[artist]', '[seat]')".
        """
        pass

    def __str__(self) -> str:
        """
        Return the ticket as a user sees it.

        The price is shown with exactly 2 decimal places.

        :return: String in format "[artist], seat [seat]: [price] EUR".
        """
        pass

    def __eq__(self, other) -> bool:
        """
        Check if two tickets are for the same seat at the same concert.

        The price does not matter.

        :param other: Any object.
        :return: True if other is a Ticket with the same artist and the same seat, False otherwise.
        """
        pass


def unique_tickets(tickets: list[Ticket]) -> list[Ticket]:
    """
    Return the tickets without repeats.

    Two tickets are repeats if they are equal (see Ticket.__eq__). Only the first one of equal tickets is kept.
    Return a new list in the same order as the given list. The given list is not changed.

    :param tickets: List of Ticket objects.
    :return: New list of Ticket objects without repeats.
    """
    pass


class Wallet:
    """03. Wallet with money and a history of operations."""

    def __init__(self, owner: str, limit: int):
        """
        Initialize an empty wallet.

        The wallet has the attributes owner, limit, balance and history.
        A new wallet has balance 0 and an empty history list.

        :param owner: Name of the owner.
        :param limit: The most money that the wallet can hold.
        """
        pass

    def deposit(self, amount: int) -> bool:
        """
        Put money into the wallet.

        The money is not added if the amount is 0 or less or the balance would get bigger than the limit.
        A successful deposit adds the text "+[amount]" to the end of the history.

        :param amount: How much money to add.
        :return: True if the money was added, False otherwise.
        """
        pass

    def pay(self, amount: int) -> bool:
        """
        Take money out of the wallet.

        The money is not taken if the amount is 0 or less or the wallet has less money than the amount.
        A successful payment adds the text "-[amount]" to the end of the history.

        :param amount: How much money to take.
        :return: True if the money was taken, False otherwise.
        """
        pass

    def send_to(self, other: "Wallet", amount: int) -> bool:
        """
        Move money from this wallet to the other wallet.

        The money is moved only if this wallet can pay the amount and the other wallet can take it.
        Check both before changing anything: if the transfer fails, neither wallet changes.
        Money can not be sent to the same Wallet object.
        A successful transfer adds "-[amount]" to this wallet's history and "+[amount]" to the other one's.

        :param other: Wallet object that gets the money.
        :param amount: How much money to send.
        :return: True if the money was moved, False otherwise.
        """
        pass

    def last_operations(self, count: int) -> list[str]:
        """
        Return the last operations of the history, the newest first.

        If the history has fewer operations than count, return all of them. For count 0 or less return [].
        The history is not changed.

        :param count: How many operations to return.
        :return: New list of operation texts.
        """
        pass

    def __str__(self) -> str:
        """
        Return the wallet as text.

        :return: String in format "[owner]: [balance]/[limit]".
        """
        pass


class Movie:
    """04. Movie. Don't change this class."""

    def __init__(self, title: str, year: int, minutes: int, genres: list[str]):
        """Initialize a movie. Don't change this method."""
        self.title = title
        self.year = year
        self.minutes = minutes
        self.genres = genres

    def __repr__(self) -> str:
        """Return the movie as a developer sees it, for example Movie('Cold Stars', 2016). Don't change this method."""
        return f"Movie('{self.title}', {self.year})"


def movies_with_genre(movies: list[Movie], genre: str) -> list[Movie]:
    """
    Find all movies that have the given genre.

    Return a new list in the same order as the given list. The given list is not changed.

    :param movies: List of Movie objects.
    :param genre: Genre to look for.
    :return: New list of movies that have the genre.
    """
    pass


def longest_movie(movies: list[Movie]) -> Movie | None:
    """
    Find the longest movie.

    If several movies are the longest, return the one that comes first in the list.

    :param movies: List of Movie objects.
    :return: The longest Movie object, None for an empty list.
    """
    pass


def minutes_by_year(movies: list[Movie]) -> dict[int, int]:
    """
    Count how many minutes of movies every year has.

    The keys of the dictionary are in the order in which the years first appear in the list.

    :param movies: List of Movie objects.
    :return: Dictionary in format {year: total minutes of the movies of that year}.
    """
    pass


def oldest_with_genres(movies: list[Movie], genres: list[str]) -> Movie | None:
    """
    Find the oldest movie that has all the given genres.

    The movie may also have other genres. If several movies are the oldest, return the first one in the list.

    :param movies: List of Movie objects.
    :param genres: Genres that the movie must have.
    :return: The oldest suitable Movie object, None if no movie has all the genres.
    """
    pass


if __name__ == "__main__":
    # --- 01. Plant ---
    fern = Plant("Fern", 10)
    print(fern)  # Fern: 0/10
    print(fern.is_thirsty())  # True
    print(fern.add_water(4))  # 0
    print(fern.add_water(8))  # 2
    print(fern)  # Fern: 10/10
    print(fern.add_water(-3))  # 0
    fern.new_day()
    fern.new_day()
    fern.new_day()
    print(fern.water)  # 4
    print(fern.is_thirsty())  # True
    fern.add_water(1)
    print(fern.is_thirsty())  # False (5 is exactly half of 10)
    cactus = Plant("Cactus", 3)
    cactus.add_water(1)
    cactus.new_day()
    print(cactus)  # Cactus: 0/3

    # --- 02. Ticket ---
    t1 = Ticket("Nublu", "A12", 35)
    t2 = Ticket("Nublu", "A12", 49.5)
    t3 = Ticket("Nublu", "B3", 35)
    t4 = Ticket("Ewert", "A12", 35)
    print(t1)  # Nublu, seat A12: 35.00 EUR
    print(t2)  # Nublu, seat A12: 49.50 EUR
    print(repr(t3))  # Ticket('Nublu', 'B3')
    print([t1, t3])  # [Ticket('Nublu', 'A12'), Ticket('Nublu', 'B3')]
    print(t1 == t2)  # True
    print(t1 is t2)  # False (equal, but two different objects)
    print(t1 == t3)  # False
    print(t1 == t4)  # False
    print(t1 == "Nublu")  # False
    tickets = [t1, t3, t2, t4, t3]
    print(unique_tickets(tickets))  # [Ticket('Nublu', 'A12'), Ticket('Nublu', 'B3'), Ticket('Ewert', 'A12')]
    print(len(tickets))  # 5

    # --- 03. Wallet ---
    ann = Wallet("Ann", 100)
    bob = Wallet("Bob", 50)
    print(ann.deposit(70))  # True
    print(ann.deposit(40))  # False (the balance would be 110)
    print(ann.deposit(0))  # False
    print(ann.pay(20))  # True
    print(ann.pay(60))  # False
    print(ann)  # Ann: 50/100
    print(bob.deposit(45))  # True
    print(ann.send_to(bob, 10))  # False (Bob can take only 5 more)
    print(ann)  # Ann: 50/100
    print(ann.send_to(bob, 5))  # True
    print(ann.send_to(ann, 5))  # False
    print(ann, bob)  # Ann: 45/100 Bob: 50/50
    print(ann.history)  # ['+70', '-20', '-5']
    print(bob.history)  # ['+45', '+5']
    print(ann.last_operations(2))  # ['-5', '-20']
    print(ann.last_operations(10))  # ['-5', '-20', '+70']
    print(ann.last_operations(0))  # []
    print(ann.history)  # ['+70', '-20', '-5']

    # --- 04. Movies ---
    movies = [
        Movie("Cold Stars", 2016, 116, ["sci-fi", "drama"]),
        Movie("The Long Night", 1979, 117, ["sci-fi", "horror"]),
        Movie("Two Brothers", 2013, 87, ["drama", "war"]),
        Movie("Far Away", 2014, 169, ["sci-fi", "drama"]),
        Movie("Up There", 2013, 91, ["sci-fi", "thriller"]),
        Movie("The Ocean", 1972, 169, ["sci-fi", "drama"]),
    ]
    print(movies_with_genre(movies, "drama"))
    # [Movie('Cold Stars', 2016), Movie('Two Brothers', 2013), Movie('Far Away', 2014), Movie('The Ocean', 1972)]
    print(movies_with_genre(movies, "comedy"))  # []
    print(longest_movie(movies))  # Movie('Far Away', 2014)
    print(longest_movie([]))  # None
    print(minutes_by_year(movies))  # {2016: 116, 1979: 117, 2013: 178, 2014: 169, 1972: 169}
    print(oldest_with_genres(movies, ["sci-fi", "drama"]))  # Movie('The Ocean', 1972)
    print(oldest_with_genres(movies, ["war"]))  # Movie('Two Brothers', 2013)
    print(oldest_with_genres(movies, ["horror", "drama"]))  # None
