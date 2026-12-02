"""Задание 10: найди и исправь ошибки (как pr05_codestyle).

Код ниже написан почти правильно, но в нём спрятано несколько ошибок.
Докстринги и комментарии в __main__ правильные: код должен делать то, что в них написано.
Запусти файл, сравни вывод с комментариями и исправляй по одной ошибке за раз.
Подсказка: ошибок 9, и некоторые из них проявятся только после того, как исправишь другие.
"""

import json


class Player:
    """Player who scores goals."""

    def __init__(self, name: str):
        """
        Initialize a player without goals.

        :param name: Name of the player.
        """
        self.name = name
        self.goals = 0

    def score(self, goals: int = 1) -> None:
        """
        Add goals to the player.

        Goals of 0 or less do not change anything.

        :param goals: Number of new goals.
        """
        self.goals = goals

    def __eq__(self, other) -> bool:
        """
        Check if two players are the same player.

        :param other: Any object.
        :return: True if other is a Player with the same name, False otherwise.
        """
        return self.name == other.name

    def to_dict(self) -> dict:
        """
        Return the player as a dictionary.

        :return: Dictionary in format {"name": [name], "goals": [goals]}.
        """
        return {"name": self.name, "goals": self.goals}


class Team:
    """Team of players. One Player object can play in several teams."""

    def __init__(self, name: str, players: list = []):
        """
        Initialize a team.

        Without the players argument every team gets its own new empty list.

        :param name: Name of the team.
        :param players: List of Player objects.
        """
        self.name = name
        self.players = players

    def add(self, player: Player) -> bool:
        """
        Add the player to the end of the team's players.

        The team keeps the given Player object.
        The player is not added if an equal player (see Player.__eq__) is already in the team.

        :param player: Player object.
        :return: True if the player was added, False otherwise.
        """
        if player.name in self.players:
            return False
        self.players.append(player)
        return True

    def top_scorer(self) -> Player | None:
        """
        Find the player with the most goals.

        If several players have the most goals, return the one that was added first.

        :return: Player object, None for a team without players.
        """
        best = self.players[0]
        for player in self.players:
            if player.goals >= best.goals:
                best = player
        return best

    def total_goals(self) -> int:
        """
        Return the goals of the whole team.

        :return: Sum of the goals of the players.
        """
        result = 0
        for player in self.players:
            result += player.goals
        return result

    def to_dict(self) -> dict:
        """
        Return the team as a dictionary.

        :return: Dictionary in format {"name": [name], "players": [list of players as dictionaries]}.
        """
        return {"name": self.name, "players": [player.to_dict for player in self.players]}

    def save(self, filename: str) -> None:
        """
        Write the team to a JSON file. The content of the file is the dictionary that to_dict gives.

        :param filename: Name of the JSON file.
        """
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.to_dict(), file, indent=4)

    def load(self, filename: str) -> None:
        """
        Read the team from a JSON file that was written by save.

        The name and the players that the team had before are replaced by the ones from the file.
        Every player in the file becomes a new Player object with the same name and goals.

        :param filename: Name of the JSON file.
        """
        with open(filename, encoding="utf-8") as file:
            data = json.load(file)
        self.name = data["name"]
        self.players = []
        for player_data in data["players"]:
            player = Player(player_data["name"])
            self.players.append(player)


if __name__ == "__main__":
    mia = Player("Mia")
    leo = Player("Leo")
    tigers = Team("Tigers")
    lions = Team("Lions")
    print(tigers.add(mia))  # True
    print(tigers.add(Player("Mia")))  # False (an equal player is already in the team)
    print(lions.add(leo))  # True
    print(len(tigers.players), len(lions.players))  # 1 1
    print(Team("Bears").top_scorer())  # None

    mia.score(2)
    mia.score()
    mia.score(-5)
    print(mia.goals)  # 3
    print(mia == Player("Mia"))  # True
    print(mia == "Mia")  # False

    print(tigers.add(leo))  # True (Leo plays in both teams, the teams have the same Player object)
    leo.score(3)
    print(lions.total_goals())  # 3
    print(tigers.total_goals())  # 6
    print(tigers.top_scorer().name)  # Mia (Mia and Leo both have 3 goals, Mia was added first)

    tigers.save("tigers.json")  # creates the file tigers.json, open it and look at the result
    copy = Team("Copy", [Player("Old")])
    copy.load("tigers.json")
    print(copy.name)  # Tigers
    print(len(copy.players))  # 2
    print(copy.total_goals())  # 6
    print(copy.players[0] is mia)  # False (new Player objects were created)
