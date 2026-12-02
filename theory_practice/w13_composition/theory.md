# ООП: композиция, общие объекты, связи, JSON

## 1. Композиция: «имеет» (has-a)

Композиция — это когда объект хранит в своих атрибутах другие объекты. Большая вещь собирается из маленьких: у машины есть двигатель, у команды есть игроки, у заказа есть строки заказа.

```python
class Engine:
    def __init__(self, power: int):
        self.power = power


class Car:
    def __init__(self, model: str, power: int):
        self.model = model
        self.engine = Engine(power)   # машина сама создает свой двигатель


car = Car("Golf", 110)
print(car.engine.power)               # 110: идем по цепочке объектов
```

Проверка, что нужна композиция: фраза «X **имеет** Y» звучит правильно. «Машина имеет двигатель» — да. «Машина является двигателем» — нет. Для «является» нужно наследование, это неделя 14.

## 2. Кто создает объект: две разновидности

**Объект создается внутри и принадлежит только владельцу.** Владелец сам вызывает конструктор, снаружи этот объект никто не видит:

```python
class Order:
    def __init__(self):
        self.lines = []

    def add_line(self, product: str, price: float, quantity: int):
        self.lines.append(OrderLine(product, price, quantity))  # создает сам
```

**Объект создан снаружи и передан внутрь, то есть он общий.** Он живет сам по себе, и на него могут ссылаться несколько владельцев:

```python
address = Address("Ehitajate tee 5", "Tallinn")
alice = Person("Alice", address)
bob = Person("Bob", address)      # тот же самый объект адреса
```

## 3. Ссылки: переменная — это ярлык, а не коробка

Это главное, что нужно понять в этой неделе. При присваивании и передаче в функцию объект **не копируется**, передается ссылка на тот же объект.

```python
address.city = "Tartu"
print(alice.address.city)   # Tartu
print(bob.address.city)     # Tartu: объект один, изменился для всех
print(alice.address is bob.address)   # True
```

Как отличить «изменить объект» от «привязать ярлык к другому объекту»:

```python
alice.address.city = "Narva"          # меняем ОБЩИЙ объект: Bob тоже видит Narva
alice.address = Address("Uus 1", "Pärnu")  # у Alice теперь ДРУГОЙ объект, Bob не затронут
```

С списками то же самое:

```python
a = [1, 2]
b = a           # тот же список
b.append(3)
print(a)        # [1, 2, 3]

c = a.copy()    # новый список (или list(a), или a[:])
c.append(4)
print(a)        # [1, 2, 3], не изменился
```

**Поверхностная копия.** `a.copy()` копирует только сам список, а объекты внутри остаются те же. Если в списке объекты `Person`, то в копии будут те же самые люди.

## 4. Защита внутреннего списка

Если метод возвращает свой внутренний список, вызывающий код может его испортить:

```python
class Team:
    def __init__(self):
        self.players = []

    def get_players(self) -> list:
        return self.players        # отдаем свой список


team = Team()
team.get_players().append("hacker")   # попало прямо внутрь команды, мимо всех проверок
```

Поэтому часто возвращают копию: `return self.players.copy()` или `return list(self.players)`. Читай задание: если в docstring сказано «returns a copy» или «changing the returned list does not change the team», копия обязательна.

## 5. Связи между объектами

### Один ко многим

У одного учителя много курсов, у курса один учитель. Обычно «один» хранит список «многих», или «многие» хранят ссылку на «одного», или и то и другое.

### Двусторонняя связь

Если связь хранится с обеих сторон, обе стороны должны меняться **вместе**. Иначе данные начнут противоречить друг другу.

```python
class Course:
    def set_teacher(self, teacher):
        if self.teacher is not None:
            self.teacher.courses.remove(self)   # 1. отвязать от старого
        self.teacher = teacher                  # 2. запомнить нового
        teacher.courses.append(self)            # 3. привязать к новому
```

Удобное правило: изменения связи делает один метод. Тогда невозможно поменять одну сторону и забыть про другую.

### Поиск и удаление по признаку

```python
def find_by_name(self, name: str):
    for person in self.people:
        if person.name == name:
            return person
    return None              # после цикла, а не внутри else на первой итерации
```

**Ловушка:** удалять из списка, по которому идешь циклом `for`. Элементы сдвигаются, и часть пропускается. Лучше построить новый список: `self.items = [x for x in self.items if not cond(x)]`. Или удалить найденный объект после цикла.

`list.remove(x)` удаляет первый элемент, который `== x`. Если в классе определен `__eq__`, удалится первый равный по данным, а не обязательно тот же самый объект.

## 6. Объекты и JSON

JSON умеет хранить только простые типы: `dict`, `list`, `str`, `int`, `float`, `bool`, `None`. Объект своего класса в JSON напрямую не превратить: `json.dumps(obj)` выдаст `TypeError: Object of type X is not JSON serializable`.

Поэтому объект сначала переводят в словарь, а при чтении собирают обратно:

```python
import json


class Pet:
    def __init__(self, name: str, species: str, age: int):
        self.name = name
        self.species = species
        self.age = age

    def to_dict(self) -> dict:
        return {"name": self.name, "species": self.species, "age": self.age}


def pet_from_dict(data: dict) -> Pet:
    return Pet(data["name"], data["species"], data["age"])


pets = [Pet("Muri", "cat", 3), Pet("Rex", "dog", 5)]

text = json.dumps([pet.to_dict() for pet in pets])      # объекты -> словари -> строка JSON
loaded = [pet_from_dict(d) for d in json.loads(text)]   # строка -> словари -> объекты
```

Работа с файлом:

```python
with open("pets.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)       # dump/load работают с файлом

with open("pets.json", encoding="utf-8") as file:
    data = json.load(file)
```

`dumps`/`loads` (с `s` = string) работают со строкой, `dump`/`load` — с файлом.

Вложенные объекты: если у заказа есть строки заказа, `to_dict` заказа вызывает `to_dict` каждой строки, а чтение собирает строки обратно.

Ключи словаря в JSON всегда строки: `{1: "a"}` после `dumps` и `loads` станет `{"1": "a"}`.

## 7. Частые ошибки

| Ошибка | Что случится |
|---|---|
| Ожидание, что присваивание копирует объект | Изменение «через другое имя» меняет оригинал |
| Возврат внутреннего списка вместо копии | Внешний код меняет состояние объекта в обход проверок |
| Двусторонняя связь меняется только с одной стороны | Учитель «не знает» о своем курсе |
| `return None` внутри `else` в цикле поиска | Находится только первый элемент |
| Удаление из списка во время `for` по нему | Пропущенные элементы |
| `json.dumps(obj)` для своего объекта | `TypeError: not JSON serializable` |
| Создание нового объекта там, где нужен переданный | Две независимые копии вместо одной общей |

## 8. Проверь себя

1. Что напечатает код?
   ```python
   class Box:
       def __init__(self, items):
           self.items = items

   things = ["pen"]
   box = Box(things)
   things.append("cup")
   print(box.items)
   ```
   Как изменить `__init__`, чтобы коробка не зависела от списка `things`?
2. `team.get_players()` возвращает `self.players.copy()`. Что изменится внутри команды после `team.get_players()[0].name = "X"`? А после `team.get_players().clear()`? Почему ответы разные?
3. У `alice` и `bob` один и тот же объект адреса. Что увидит `bob` в каждом случае?
   а) `alice.address.street = "Uus 2"`
   б) `alice.address = Address("Uus 2", "Tallinn")`
4. Почему `json.dumps(car)` не работает, а `json.dumps(car.to_dict())` работает? Что должен вернуть `to_dict`, если внутри машины есть объект `Engine`?
5. В курсе `Course.set_teacher` только присваивает `self.teacher = teacher`, а `Teacher` хранит список своих курсов. Что пойдет не так после смены учителя?
