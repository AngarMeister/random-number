"""Неделя 14. Наследование, полиморфизм и управление состоянием."""

import unittest


class Job:
    """01. Работа в мастерской. Сохрани title и setup_minutes."""

    def __init__(self, title: str, setup_minutes: int):
        raise NotImplementedError

    def estimate(self) -> int:
        """Верни время подготовки в минутах."""
        raise NotImplementedError


class PrintJob(Job):
    """01. Печать. Хранит также pages — количество страниц."""

    def __init__(self, title: str, setup_minutes: int, pages: int):
        raise NotImplementedError

    def estimate(self) -> int:
        """Верни время подготовки плюс две минуты на страницу."""
        raise NotImplementedError


class CutJob(Job):
    """01. Резка. Хранит также pieces — количество деталей."""

    def __init__(self, title: str, setup_minutes: int, pieces: int):
        raise NotImplementedError

    def estimate(self) -> int:
        """Верни время подготовки плюс три минуты на деталь."""
        raise NotImplementedError


class QueueError(Exception):
    """Общая ошибка очереди."""


class EmptyQueueError(QueueError):
    """03. Очередь пуста."""


class BudgetExceededError(QueueError):
    """03. На первую работу не хватает времени."""


class WorkQueue:
    """02. Очередь работ. Храни свой список в _jobs."""

    def __init__(self):
        raise NotImplementedError

    def add(self, job: Job) -> None:
        """Поставь работу в конец очереди."""
        raise NotImplementedError

    def get_jobs(self) -> list[Job]:
        """Верни копию списка. Сами объекты Job в списке остаются теми же."""
        raise NotImplementedError

    def total_minutes(self) -> int:
        """Сложи результаты estimate() всех работ. Для пустой очереди верни 0.

        Вызови estimate() одинаково для любой работы, без проверки её класса.
        """
        raise NotImplementedError

    def run_next(self, budget: int) -> Job:
        """03. Сними с очереди и верни первую работу, если она укладывается в budget.

        Для пустой очереди подними EmptyQueueError. Если оценка первой
        работы больше budget, подними BudgetExceededError и сохрани очередь.
        budget — неотрицательное целое число минут.
        """
        raise NotImplementedError


class PracticeTests(unittest.TestCase):
    """Самопроверка."""

    def test_01_estimates(self):
        base_job = Job("Проверка", 4)
        print_job = PrintJob("Афиша", 3, 5)
        cut_job = CutJob("Трафарет", 7, 2)

        self.assertEqual(base_job.estimate(), 4)
        self.assertIsInstance(print_job, Job)
        self.assertIsInstance(cut_job, Job)
        self.assertEqual(print_job.title, "Афиша")
        self.assertEqual(print_job.pages, 5)
        self.assertEqual(print_job.estimate(), 13)
        self.assertEqual(cut_job.pieces, 2)
        self.assertEqual(cut_job.estimate(), 13)
        self.assertEqual(PrintJob("Черновик", 3, 0).estimate(), 3)

    def test_02_polymorphism(self):
        class CalibrationJob(Job):
            def estimate(self) -> int:
                return 6

        queue = WorkQueue()
        self.assertEqual(queue.total_minutes(), 0)
        self.assertIsNone(queue.add(PrintJob("Афиша", 2, 4)))
        queue.add(CutJob("Трафарет", 1, 2))
        queue.add(CalibrationJob("Калибровка", 0))
        self.assertEqual(queue.total_minutes(), 23)

    def test_02_queue_copy(self):
        queue = WorkQueue()
        job = Job("Проверка", 4)
        queue.add(job)
        snapshot = queue.get_jobs()

        self.assertIs(snapshot[0], job)
        snapshot.clear()
        self.assertEqual(queue.get_jobs(), [job])
        self.assertEqual(WorkQueue().get_jobs(), [])

    def test_03_errors_and_fifo(self):
        queue = WorkQueue()
        first = PrintJob("Афиша", 2, 4)
        second = CutJob("Трафарет", 1, 2)

        self.assertTrue(issubclass(EmptyQueueError, QueueError))
        self.assertTrue(issubclass(BudgetExceededError, QueueError))
        with self.assertRaises(EmptyQueueError):
            queue.run_next(10)

        queue.add(first)
        queue.add(second)
        with self.assertRaises(BudgetExceededError):
            queue.run_next(7)
        self.assertEqual(queue.get_jobs(), [first, second])
        self.assertIs(queue.run_next(10), first)
        self.assertEqual(queue.get_jobs(), [second])
        self.assertIs(queue.run_next(7), second)
        self.assertEqual(queue.get_jobs(), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
