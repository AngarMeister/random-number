# ООП с несколькими классами: наследование, полиморфизм, исключения, инкапсуляция

## 1. Наследование: «является» (is-a)

Наследование — это когда новый класс берет всё от существующего и что-то добавляет или меняет.

```python
class Animal:                       # родитель (базовый класс, суперкласс)
    def __init__(self, name: str):
        self.name = name

    def describe(self) -> str:
        return f"{self.name} is an animal"


class Dog(Animal):                  # потомок (подкласс): в скобках родитель
    def bark(self) -> str:
        return "Woof"


rex = Dog("Rex")        # __init__ взят у Animal
print(rex.describe())   # Rex is an animal: метод тоже унаследован
print(rex.bark())       # Woof: свой метод
```

Проверка: фраза «X **является** Y» должна звучать правильно. «Собака является животным» — наследование. «Карта является счетом» — нет, у карты **есть** счет, значит, это композиция (неделя 13). Если сомневаешься, обычно выбирай композицию.

## 2. `super()` и конструктор потомка

Если у потомка свой `__init__`, родительский **сам не вызовется**. Его нужно вызвать явно через `super()`, иначе атрибуты родителя не появятся:

```python
class Dog(Animal):
    def __init__(self, name: str, breed: str):
        super().__init__(name)   # родитель заполнит self.name
        self.breed = breed       # потомок добавляет свое
```

Если `super().__init__(name)` забыть, `rex.name` выдаст `AttributeError`.

Если потомку не нужно ничего добавлять в конструктор, `__init__` в нем не пишут вообще, и используется родительский.

## 3. Переопределение методов

Потомок может написать метод с тем же именем, что у родителя. Тогда для объектов потомка вызывается его версия:

```python
class Cat(Animal):
    def describe(self) -> str:                      # переопределяем
        return f"{self.name} is a cat"
```

Можно не заменять поведение целиком, а **расширить** его, вызвав версию родителя:

```python
class Manager(Employee):
    def yearly_pay(self) -> int:
        return super().yearly_pay() + self.bonus   # расчет родителя плюс свое
```

Так не приходится копировать код родителя: если родитель поменяет расчет, потомок получит изменение автоматически.

Поиск метода идет снизу вверх: сначала в классе объекта, потом у родителя, потом у родителя родителя и так далее. Все классы в конце наследуют `object`.

## 4. Полиморфизм

Одна и та же операция работает с объектами разных классов, и каждый объект выполняет ее по-своему. Вызывающему коду не нужно знать точный класс:

```python
shapes = [Circle(1), Rectangle(2, 3), Square(2)]
for shape in shapes:
    print(shape.area())          # у каждой фигуры своя формула
```

Без полиморфизма пришлось бы писать `if type(shape) == Circle: ... elif ...`, и при новой фигуре этот код снова пришлось бы менять. С полиморфизмом новая фигура просто реализует свой `area()`.

### Общий интерфейс в базовом классе

Базовый класс объявляет метод, а реализуют его потомки. Если потомок забыл его реализовать, пусть будет понятная ошибка:

```python
class Shape:
    def area(self) -> float:
        raise NotImplementedError("Subclasses must implement area")

    def describe(self) -> str:
        return f"{type(self).__name__} with area {self.area():.2f}"   # работает для любой фигуры
```

`describe` написан один раз в родителе, но вызывает `self.area()`, то есть версию конкретного потомка. В этом и суть полиморфизма.

`type(self).__name__` — имя класса объекта как строка: `"Circle"`, `"Square"`.

## 5. `isinstance` против `type`

```python
square = Square(2)          # Square(Rectangle)
type(square) == Rectangle   # False: тип ровно Square
isinstance(square, Rectangle)  # True: квадрат является прямоугольником
isinstance(square, (Circle, Square))  # можно проверять сразу несколько классов
```

Для проверки «подходит ли объект» почти всегда нужен `isinstance`, потому что он учитывает наследников. `type(x) == ...` — частая ошибка в заданиях на codestyle: из-за нее объекты подклассов ошибочно отвергаются.

## 6. Свои исключения

Свое исключение — это класс, унаследованный от `Exception` или от другого исключения. Тело может быть пустым, хватит docstring:

```python
class InventoryError(Exception):
    """Base error of the inventory."""


class OutOfStockError(InventoryError):
    """Not enough items in stock."""
```

Выбрасывать с сообщением:

```python
raise OutOfStockError(f"Only {count} {name} left")
```

### Ловить и выбрасывать: кто что делает

- **Выбрасывает** тот, кто обнаружил проблему: `withdraw` видит, что денег не хватает, и делает `raise`.
- **Ловит** тот, кто знает, что с проблемой делать: например, вызывающий код показывает сообщение пользователю.

```python
try:
    inventory.remove("apple", 10)
except OutOfStockError as error:
    print(error)                   # текст из raise
```

`try/except` вокруг кода, который никогда не выбросит это исключение, бесполезен. Частая ошибка — ставить `try/except PaymentError` вокруг `self.balance -= amount`: вычитание само ничего не выбрасывает.

### Иерархия исключений

`except` ловит указанный класс **и всех его потомков**:

```python
try:
    ...
except InventoryError:        # поймает и OutOfStockError, и UnknownItemError
    ...
```

Поэтому порядок `except` важен: сначала конкретные, потом общие. Если первым стоит общий, до конкретного дело не дойдет.

### Полная форма

```python
try:
    value = risky()
except ValueError as error:   # если было исключение ValueError
    print("Bad value:", error)
else:                         # если исключения НЕ было
    print("Got", value)
finally:                      # выполняется ВСЕГДА, даже после return
    print("done")
```

### Исключение прерывает выполнение

После `raise` (или ошибки в вызванной функции) остаток функции не выполняется. Отсюда простой способ «если не получилось, ничего не меняй»: сначала сделать рискованное действие, потом менять состояние.

```python
def settle(self):
    self.get_account().withdraw(self.debt)  # если здесь вылетит ошибка...
    self.debt = 0                            # ...эта строка не выполнится
```

Не стоит ловить всё подряд через `except Exception:` или голый `except:`. Так прячутся настоящие ошибки, включая опечатки в коде.

## 7. Инкапсуляция

Объект прячет свое внутреннее состояние и дает менять его только через методы, которые следят за правилами. Иначе любой код может написать `account.balance = -1000`, и все проверки в `withdraw` теряют смысл.

В Python нет настоящих приватных полей, есть соглашения:

| Запись | Смысл |
|---|---|
| `self.name` | публичное, можно трогать снаружи |
| `self._name` | «внутреннее»: снаружи технически можно, но не принято |
| `self.__name` | «приватное»: Python переименовывает поле, и снаружи его так просто не достать |

### Name mangling: как работает `__`

Внутри класса `Card` запись `self.__account` Python превращает в `self._Card__account`. Имя класса подставляется по месту, **где написан код**, а не по классу объекта.

Отсюда ловушка при наследовании:

```python
class Card:
    def __init__(self, account):
        self.__account = account          # на самом деле self._Card__account


class CreditCard(Card):
    def settle(self):
        self.__account.withdraw(...)      # ищет self._CreditCard__account -> AttributeError
```

Потомок не видит `__`-поля родителя по их имени. Решения:
- обращаться через метод родителя: `self.get_account()`; обычно так и задумано;
- или делать поле `_account` с одним подчеркиванием, если потомкам нужен прямой доступ.

### Геттеры, сеттеры, `@property`

Классический вариант, как в заданиях курса:

```python
def get_limit(self) -> int:
    return self.__limit

def set_limit(self, limit: int) -> None:
    if limit < self.__debt:                 # проверяем НОВОЕ значение
        raise ValueError("Limit is smaller than the debt")
    self.__limit = limit
```

Pythonic-вариант, `@property`: снаружи выглядит как обычный атрибут, но чтение и запись проходят через методы:

```python
class Thermostat:
    def __init__(self, target: int):
        self.target = target                # проходит через сеттер ниже, проверка работает и тут

    @property
    def target(self) -> int:
        return self.__target

    @target.setter
    def target(self, value: int) -> None:
        if not 10 <= value <= 30:
            raise ValueError("Target must be between 10 and 30")
        self.__target = value


t = Thermostat(20)
t.target = 25        # вызывается сеттер
t.target = 50        # ValueError
```

Если у свойства нет `.setter`, оно доступно только для чтения: `t.target = 5` выдаст `AttributeError`.

## 8. Композиция или наследование

| | Наследование | Композиция |
|---|---|---|
| Связь | является (is-a) | имеет (has-a) |
| Пример | `Square(Rectangle)`, `Manager(Employee)` | `Card` хранит `Account`, `Car` хранит `Engine` |
| Признак ошибки | у потомка появляются лишние, бессмысленные для него методы и данные | — |

Если `Card` унаследовать от `Account`, у карты появится собственный баланс, отдельный от счета, и два независимых «счета» вместо одного. Это признак того, что наследование выбрано неверно.

## 9. Частые ошибки

| Ошибка | Что случится |
|---|---|
| Забыт `super().__init__(...)` в потомке | `AttributeError` на полях родителя |
| `type(x) == Parent` вместо `isinstance` | Объекты подклассов отвергаются |
| Копия кода родителя вместо `super().method()` | Дублирование, расхождения при изменениях |
| `try/except` вокруг кода, который не выбрасывает исключение | Проверка не работает никогда |
| Сначала `except Exception`, потом конкретный | Конкретный `except` недостижим |
| В сеттере проверяется старое значение (`self.__x`), а не новое (`x`) | Недопустимое значение проходит |
| `self.__field` родителя в потомке | `AttributeError` из-за name mangling |
| Прямое изменение `obj._x` снаружи вместо метода | Обход проверок, нарушение инкапсуляции |
| Наследование там, где нужна композиция | Дублированное состояние, лишние методы |

## 10. Проверь себя

1. Что напечатает код?
   ```python
   class A:
       def hello(self):
           return "A"

       def greet(self):
           return "I am " + self.hello()

   class B(A):
       def hello(self):
           return "B"

   print(B().greet())
   ```
2. У `class Square(Rectangle)` есть `__init__(self, side)`, но в нем нет `super().__init__(...)`. Что будет при вызове `Square(3).area()`, если `area` написан в `Rectangle` и использует `self.width`?
3. Есть `except InventoryError:`, а ниже `except OutOfStockError:`. Выбрасывается `OutOfStockError`. Какой блок сработает? Как переставить блоки, чтобы сработал второй?
4. Почему в `CreditCard` нельзя написать `self.__account`, если поле создано в `Card`? Как называется поле на самом деле?
5. Что напечатается?
   ```python
   def f():
       try:
           return "try"
       finally:
           print("finally")

   print(f())
   ```
