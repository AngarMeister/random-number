"""Задание 09: объекты и JSON (как неделя 13, pr04).

Дневник тренировок: дневник владеет тренировками, а тренировка — упражнениями.
Нужно уметь записать всё в JSON-файл и потом заново собрать объекты из файла.

Замени pass своим решением. Запусти файл: в комментариях справа написано, что должно получиться.
После запуска появится файл training.json — открой его и посмотри, что получилось.
"""

import json


class Exercise:
    """09. One exercise of a workout."""

    def __init__(self, name: str, minutes: int):
        """
        Initialize an exercise.

        :param name: Name of the exercise.
        :param minutes: Duration in minutes.
        """
        pass

    def __str__(self) -> str:
        """
        Return the exercise as text.

        :return: String in format "[name] [minutes] min".
        """
        pass

    def to_dict(self) -> dict:
        """
        Return the exercise as a dictionary.

        :return: Dictionary in format {"name": [name], "minutes": [minutes]}.
        """
        pass


class Workout:
    """09. Workout on one day. The workout creates and keeps its own Exercise objects."""

    def __init__(self, date: str):
        """
        Initialize a workout without exercises.

        The workout has the attributes date and exercises (list of Exercise objects).

        :param date: Date of the workout, for example "2026-11-23".
        """
        pass

    def add(self, name: str, minutes: int) -> Exercise:
        """
        Create a new exercise and add it to the end of the workout's exercises.

        :param name: Name of the exercise.
        :param minutes: Duration in minutes.
        :return: The new Exercise object.
        """
        pass

    def total_minutes(self) -> int:
        """
        Return the duration of the workout.

        :return: Sum of the minutes of the exercises, 0 for a workout without exercises.
        """
        pass

    def __str__(self) -> str:
        """
        Return the workout as text.

        :return: String in format "[date]: [exercise 1], [exercise 2], ..." or "[date]: rest day" without exercises.
        """
        pass

    def to_dict(self) -> dict:
        """
        Return the workout as a dictionary.

        :return: Dictionary in format {"date": [date], "exercises": [list of exercises as dictionaries]}.
        """
        pass


class TrainingLog:
    """09. Training log of one person. The log creates and keeps its own Workout objects."""

    def __init__(self, owner: str):
        """
        Initialize a log without workouts.

        The log has the attributes owner and workouts (list of Workout objects).

        :param owner: Name of the owner.
        """
        pass

    def add_workout(self, date: str) -> Workout:
        """
        Create a new workout without exercises and add it to the end of the log's workouts.

        :param date: Date of the workout.
        :return: The new Workout object.
        """
        pass

    def total_minutes(self) -> int:
        """
        Return the minutes of all workouts.

        :return: Sum of the minutes of all workouts, 0 for a log without workouts.
        """
        pass

    def best_workout(self) -> Workout | None:
        """
        Find the longest workout.

        If several workouts are the longest, return the one that comes first.

        :return: Workout object, None for a log without workouts.
        """
        pass

    def save(self, filename: str) -> None:
        """
        Write the log to a JSON file.

        The content of the file is a dictionary in format {"owner": [owner], "workouts": [list of workout dicts]}.

        :param filename: Name of the JSON file.
        """
        pass

    def load(self, filename: str) -> None:
        """
        Read the log from a JSON file that was written by save.

        The owner and the workouts that the log had before are replaced by the ones from the file.
        The log creates new Workout and Exercise objects for everything in the file.

        :param filename: Name of the JSON file.
        """
        pass


if __name__ == "__main__":
    log = TrainingLog("Kati")
    monday = log.add_workout("2026-11-23")
    print(monday.add("running", 30))  # running 30 min
    monday.add("stretching", 10)
    log.add_workout("2026-11-24")
    friday = log.add_workout("2026-11-27")
    friday.add("swimming", 45)

    print(monday)  # 2026-11-23: running 30 min, stretching 10 min
    print(log.workouts[1])  # 2026-11-24: rest day
    print(monday.total_minutes())  # 40
    print(log.total_minutes())  # 85
    print(log.best_workout())  # 2026-11-27: swimming 45 min
    print(TrainingLog("Nobody").best_workout())  # None
    print(monday.to_dict())
    # {'date': '2026-11-23', 'exercises': [{'name': 'running', 'minutes': 30}, {'name': 'stretching', 'minutes': 10}]}

    log.save("training.json")  # creates the file training.json, open it and look at the result

    # Another program run: the log gets its workouts back from the file
    other = TrainingLog("Somebody")
    other.add_workout("2000-01-01")
    other.load("training.json")
    print(other.owner)  # Kati
    print(len(other.workouts))  # 3
    print(other.workouts[0])  # 2026-11-23: running 30 min, stretching 10 min
    print(other.workouts[0] is log.workouts[0])  # False (new objects were created)
    print(other.total_minutes())  # 85
    other.workouts[1].add("yoga", 20)
    print(other.workouts[1])  # 2026-11-24: yoga 20 min
    print(log.workouts[1])  # 2026-11-24: rest day
