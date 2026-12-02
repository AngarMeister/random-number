"""Задания 05–07: объекты внутри объектов (как неделя 13, pr01–pr03).

05 — композиция: объект создаёт свои части сам, и они ни с кем не делятся.
06 — общий объект: несколько объектов хранят один и тот же объект, который им передали.
07 — всё вместе: объект владеет своими строками, а строки ссылаются на общие объекты.

Замени pass своим решением. Запусти файл: в комментариях справа написано, что должно получиться.
Решай по порядку, а блоки заданий, до которых ещё не дошёл, закомментируй.
"""


class Engine:
    """05. Engine of a car."""

    def __init__(self, power: int):
        """
        Initialize a new engine.

        The engine has the attributes power and hours. A new engine has worked 0 hours.

        :param power: Power of the engine in kW.
        """
        pass

    def __str__(self) -> str:
        """
        Return the engine as text.

        :return: String in format "[power] kW engine, [hours] h".
        """
        pass


class Car:
    """05. Car that has its own Engine object."""

    def __init__(self, name: str, power: int):
        """
        Initialize a car with a new engine.

        The car has the attributes name and engine. The car creates its own Engine object,
        so two cars never have the same Engine object.

        :param name: Name of the car.
        :param power: Power of the car's engine in kW.
        """
        pass

    def drive(self, hours: int) -> None:
        """
        Drive the car. The engine of the car works the given hours.

        Hours of 0 or less do not change anything.

        :param hours: How many hours the car is driven.
        """
        pass

    def replace_engine(self, power: int) -> None:
        """
        Put a new engine into the car.

        The new engine has worked 0 hours. The old Engine object does not change.

        :param power: Power of the new engine in kW.
        """
        pass

    def has_same_power(self, other: "Car") -> bool:
        """
        Check if two cars have engines with the same power.

        :param other: Car object to compare with.
        :return: True if the engines of the cars have the same power, False otherwise.
        """
        pass

    def __str__(self) -> str:
        """
        Return the car as text.

        :return: String in format "[name] with [engine as text]".
        """
        pass


class Coach:
    """06. Coach of sports teams."""

    def __init__(self, name: str):
        """
        Initialize a coach.

        :param name: Name of the coach.
        """
        pass


class Team:
    """06. Sports team. Several teams can have the same Coach object."""

    def __init__(self, name: str, coach: Coach):
        """
        Initialize a team without players.

        The team has the attributes name, coach and players (list of player names).
        The team keeps the given Coach object.

        :param name: Name of the team.
        :param coach: Coach object of the team.
        """
        pass

    def add_player(self, name: str) -> bool:
        """
        Add a player to the end of the team's players.

        The player is not added if a player with the same name is already in the team.

        :param name: Name of the player.
        :return: True if the player was added, False otherwise.
        """
        pass

    def remove_player(self, name: str) -> bool:
        """
        Remove the player from the team.

        :param name: Name of the player.
        :return: True if the player was in the team, False otherwise.
        """
        pass

    def same_coach(self, other: "Team") -> bool:
        """
        Check if two teams have the same Coach object.

        Two different Coach objects with the same name are not the same coach.

        :param other: Team object to compare with.
        :return: True if both teams have the same Coach object, False otherwise.
        """
        pass

    def change_coach(self, coach: Coach) -> None:
        """
        Give the team another coach. The other teams of the old coach do not change.

        :param coach: Coach object of the new coach.
        """
        pass

    def __str__(self) -> str:
        """
        Return the team as text.

        :return: String in format "[name] (players: [number of players]), coach [name of the coach]".
        """
        pass


class Ingredient:
    """07. Ingredient with a price for one unit."""

    def __init__(self, name: str, price: int):
        """
        Initialize an ingredient.

        :param name: Name of the ingredient.
        :param price: Price of one unit in cents.
        """
        pass


class RecipeLine:
    """07. One line of a recipe: an ingredient and its amount."""

    def __init__(self, ingredient: Ingredient, amount: int):
        """
        Initialize a recipe line.

        The line has the attributes ingredient and amount. The line keeps the given Ingredient object.

        :param ingredient: Ingredient object.
        :param amount: Number of units.
        """
        pass

    def cost(self) -> int:
        """
        Return the cost of the line.

        :return: Price of the ingredient multiplied by the amount.
        """
        pass

    def __str__(self) -> str:
        """
        Return the line as text.

        :return: String in format "[amount] x [name of the ingredient]".
        """
        pass


class Recipe:
    """07. Recipe that has its own RecipeLine objects."""

    def __init__(self, name: str, portions: int):
        """
        Initialize a recipe without lines.

        The recipe has the attributes name, portions and lines (list of RecipeLine objects).

        :param name: Name of the recipe.
        :param portions: Number of portions, at least 1.
        """
        pass

    def add(self, ingredient: Ingredient, amount: int) -> None:
        """
        Add an ingredient to the recipe.

        If the recipe already has a line with this Ingredient object, the amount is added to that line.
        Otherwise a new RecipeLine is created and added to the end of the lines.
        An amount of 0 or less does not change anything.

        :param ingredient: Ingredient object.
        :param amount: Number of units.
        """
        pass

    def remove(self, ingredient: Ingredient) -> bool:
        """
        Remove the line with this Ingredient object from the recipe.

        :param ingredient: Ingredient object.
        :return: True if the recipe had such a line, False otherwise.
        """
        pass

    def cost(self) -> int:
        """
        Return the cost of the whole recipe.

        :return: Sum of the costs of the lines, 0 for a recipe without lines.
        """
        pass

    def cost_per_portion(self) -> int:
        """
        Return the cost of one portion.

        :return: Cost of the recipe divided by the portions, rounded down to a whole number.
        """
        pass

    def most_expensive_line(self) -> RecipeLine | None:
        """
        Find the line with the biggest cost.

        If several lines have the biggest cost, return the one that comes first.

        :return: RecipeLine object, None for a recipe without lines.
        """
        pass

    def __str__(self) -> str:
        """
        Return the recipe as text.

        :return: String in format "[name]: [line 1], [line 2], ..." or "[name]: empty" for a recipe without lines.
        """
        pass


if __name__ == "__main__":
    # --- 05. Composition: Car and Engine ---
    audi = Car("Audi", 110)
    skoda = Car("Skoda", 110)
    print(audi)  # Audi with 110 kW engine, 0 h
    audi.drive(5)
    audi.drive(-2)
    print(audi)  # Audi with 110 kW engine, 5 h
    print(skoda)  # Skoda with 110 kW engine, 0 h (every car has its own Engine object)
    print(audi.engine is skoda.engine)  # False
    print(audi.has_same_power(skoda))  # True
    old_engine = audi.engine
    audi.replace_engine(150)
    print(audi)  # Audi with 150 kW engine, 0 h
    print(old_engine)  # 110 kW engine, 5 h
    print(audi.has_same_power(skoda))  # False

    # --- 06. Shared object: Team and Coach ---
    kask = Coach("Kask")
    other_kask = Coach("Kask")
    tigers = Team("Tigers", kask)
    lions = Team("Lions", kask)
    bears = Team("Bears", other_kask)
    print(tigers.add_player("Mia"))  # True
    print(tigers.add_player("Leo"))  # True
    print(tigers.add_player("Mia"))  # False
    print(tigers)  # Tigers (players: 2), coach Kask
    print(lions)  # Lions (players: 0), coach Kask
    print(tigers.same_coach(lions))  # True
    print(tigers.same_coach(bears))  # False (the same name, but another Coach object)
    kask.name = "Kask-Tamm"
    print(lions)  # Lions (players: 0), coach Kask-Tamm
    print(bears)  # Bears (players: 0), coach Kask
    lions.change_coach(other_kask)
    print(lions.same_coach(bears))  # True
    print(tigers)  # Tigers (players: 2), coach Kask-Tamm
    print(tigers.remove_player("Leo"))  # True
    print(tigers.remove_player("Leo"))  # False
    print(tigers)  # Tigers (players: 1), coach Kask-Tamm

    # --- 07. Recipe, RecipeLine and Ingredient ---
    flour = Ingredient("flour", 2)
    egg = Ingredient("egg", 25)
    milk = Ingredient("milk", 3)
    pancakes = Recipe("Pancakes", 4)
    print(pancakes)  # Pancakes: empty
    pancakes.add(flour, 200)
    pancakes.add(egg, 2)
    pancakes.add(milk, 500)
    pancakes.add(egg, 1)
    pancakes.add(milk, -100)
    print(pancakes)  # Pancakes: 200 x flour, 3 x egg, 500 x milk
    print(len(pancakes.lines))  # 3
    print(pancakes.cost())  # 1975
    print(pancakes.cost_per_portion())  # 493
    print(pancakes.most_expensive_line())  # 500 x milk
    egg.price = 30  # the recipe has the same Ingredient object, so the new price counts
    print(pancakes.cost())  # 1990
    print(pancakes.add(Ingredient("egg", 30), 1))  # None
    print(pancakes)  # Pancakes: 200 x flour, 3 x egg, 500 x milk, 1 x egg (another Ingredient object)
    print(pancakes.remove(milk))  # True
    print(pancakes.remove(milk))  # False
    print(pancakes)  # Pancakes: 200 x flour, 3 x egg, 1 x egg
    print(pancakes.most_expensive_line())  # 200 x flour
    print(Recipe("Water", 1).most_expensive_line())  # None
