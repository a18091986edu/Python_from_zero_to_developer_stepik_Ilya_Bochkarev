# class UserProfile:
#     def __init__(self, username: str, email: str, password: str):
#         self.username = username
#         self._email = email
#         self.__password = password

    
#     def check_password(self, password: str) -> bool:
#         return self.__password == password
    
#     def change_password(self, new_password: str) -> None:
#         self.__password = new_password

#     def get_password(self) -> str:
#         return self.__password
    

# username, email, password, old, new = input(), input(), input(), input(), input()

# u = UserProfile(username, email, password)
# print(u.check_password(old))
# u.change_password(new)

# print(f"Username: {u.username}, email: {u._email}, password: {u.get_password()}")


# class Wallet:
#     def __init__(self, balance: str):
#         self.__balance = balance

#     @property
#     def balance(self):
#         return self.__balance

#     @balance.setter
#     def balance(self, value):
#         if value < 0:
#             raise ValueError("Баланс не может быть отрицательным")
#         self.__balance = value


# init_balance = int(input())
# new_balance = int(input())
# w = Wallet(balance=init_balance)
# w.balance = new_balance
# print(f"Баланс = {w.balance}")


# class Person:
#     def __init__(self, name: str, age: int):
#         self.name = name
#         self._age = age

#     @property
#     def age(self):
#         return self._age

#     @age.setter
#     def age(self, value):
#         if 150 < value < 0:
#             raise ValueError("Возраст не может быть отрицательным")
#         self._age = value


# name, initial_age, new_age = input(), int(input()), int(input())
# p = Person(name, initial_age)
# p.age=new_age
# print(f"Имя: {p.name}, возраст: {p.age}")



# class SecretData:
#     def __init__(self, data: str):
#         self.__secret = data

#     @property
#     def secret(self):
#         return self.__secret
    
#     @secret.deleter
#     def secret(self):
#         print("Элемент удалился")
#         del self.__secret


# secret = int(input())
# s = SecretData(secret)
# del s.secret


# class Book:
#     def __init__(self, title: str, author: str):
#         self.title = title
#         self.author = author

#     def __str__(self):
#         return f"Книга: {self.title}"
    
#     def __repr__(self):
#         return f"Book ('{self.title}', '{self.author}')"
    
    
# title, author = input(), input()
# b = Book(title, author)
# print(b)
# print(repr(b))



# class Playlist:
#     def __init__(self, tracks: list):
#         self.tracks = tracks


#     def add_track(self, track: str):
#         self.tracks.append(track)

#     def __len__(self):
#         return len(self.tracks)
    
# # lst = list(map(lambda x: x.strip(), open(0)))
# # p = Playlist(lst)

# p = Playlist([])

# while True:
#     try:
#         p.add_track(input())
#     except EOFError:
#         break

# print(len(p))


# class Multiplier:
#     def __init__(self, k: int):
#         self.k = k

#     def __call__(self, x):
#         return x * self.k
    
# x, k = int(input()), int(input())

# m = Multiplier(k)
# print(m(x))


# class CustomList:
#     def __init__(self, lst: list):
#         self.lst = lst

#     def __getitem__(self, index):
#         return self.lst[index]
    
#     def __setitem__(self, index, value):
#         if len(self.lst) > index:
#             self.lst[index] = value
#         else:
#             self.lst.append(value)




# cl = CustomList([])
# i = 0
# while True:
#     try:
#         cl[i] = int(input())
#     except EOFError:
#         break
#     i += 1

# print(cl[0])


# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

#     def __eq__(self, other):
#         if not isinstance(other, Rectangle):
#             return NotImplemented
#         return self.area() == other.area()

#     def __lt__(self, other):
#         if not isinstance(other, Rectangle):
#             return NotImplemented
#         return self.area() < other.area()


# width, height = int(input()), int(input())

# r1 = Rectangle(width, height)
# r2 = Rectangle(1, 10)

# print(r1 < r2)
# print(r1 == r2)


# class TagList:
#     def __init__(self, tags: list):
#         self.tags = tags

#     def __contains__(self, tag: str):
#         return tag in self.tags

#     def __iter__(self):
#         return iter(self.tags)

#     def __getitem__(self, index):
#         return self.tags[index]


# tags = list(map(lambda x: x.strip(), open(0)))
# t = TagList(tags[:3])


# for tag in tags[3:]:
#     print(tag in t)


# class TraceBlock:
#     def __enter__(self):
#         print("Вход в блок")

#     def __exit__(self, exc_type, exc_val, exc_tb):
#         print("Выход из блока")


# with TraceBlock():
#     print("Работаем")



# class ReversedRange:
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end

#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.end < self.start :
#             raise StopIteration
#         current = self.end
#         self.end -= 1
#         return current
    

# start, end = int(input()), int(input())
# r = ReversedRange(start, end)
# for i in r:
#     print(i)



# class Vehicle:
#     def move(self):
#         print("Транспорт едет")

# class Car(Vehicle):
#     def move(self):
#         print("Автомобиль едет")

# a = Car()
# a.move()


# class BaseLogger:
#     def log(self):
#         print("Сообщение")

# class FileLogger(BaseLogger):
#     def log(self):
#         super().log()
#         print("Сохранено в файл")


# l = FileLogger()
# l.log()


# class Painter:
#     def paint(self):
#         print("Рисую картину")

# class Writer:
#     def write(self):
#         print("Пишу текст")

# class Artist(Painter, Writer):
#     pass


# a = Artist()
# a.paint()
# a.write()


class Base:
    pass


class A(Base):
    pass


class B(Base):
    pass


class C(A, B):
    pass


print(C.__mro__)


class Animal:
    def move(self):
        pass

class Bird(Animal):
    def move(self):
        print("Птица летит")


class Mammal(Animal):
    def move(self):
        print("Млекопитающее бежит")

b = Bird()
b.move()

m = Mammal()
m.move()


class Singing:
    def sing(self):
        print("Пою")

class Dancing:
    def dance(self):
        print("Танцую")

class Performer(Singing, Dancing):
    pass


p = Performer()
p.sing()
p.dance()

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary
    

class Developer(Employee):
    def calculate_salary(self):
        return super().calculate_salary() * 1.2
    
class Manager(Employee):
    def calculate_salary(self):
        return super().calculate_salary() * 1.3
    

class TechLead(Developer, Manager):
    def calculate_salary(self):
        return super().calculate_salary() + self.salary * 0.2
    

name, salary = input(), int(input())

t = TechLead(name, salary)
print(t.calculate_salary())


class Square:
    def area(self):
        return print("Площадь квадрата")
    
class Circle:
    def area(self):
        return print("Площадь круга")
    
class Triangle:
    def area(self):
        return print("Площадь треугольника")
    

class Employee:
    def work(self):
        print("Работает...")
    
class Developer(Employee):
    def work(self):
        super().work()
        print("Пишет код")
    
Developer().work()


class Human:
    def walk(self):
        print("Иду как человек")

class Robot:
    def walk(self):
        print("Иду как робот")

def go(obj):
    obj.walk()

go(Human())
go(Robot())

class Bird:
    def fly(self):
        print("Лечу как птица")

class Airplane:
    def fly(self):
        print("Лечу как самолёт")

class SuperMan:
    def fly(self):
        print("Лечу как Супермен")


def make_fly(obj):
    obj.fly()

make_fly(Bird())
make_fly(Airplane())
make_fly(SuperMan())

a, b = int(input()), int(input())

try:
    a/b
except ZeroDivisionError:
    print("Ошибка: деление на ноль")
except ValueError:
    print("введены некорректные данные")
else:
    print(f"Результат: {a/b}")
finally:
    print("Операция завершена")
                         


class TooShortPasswordError(Exception):
    pass


def check_password(p):
    if len(p) < 8:
        raise TooShortPasswordError


p = input()
try:
    check_password(p)
except TooShortPasswordError:
    print("Пароль слишком короткий!")
else:
    print("Пароль нормальный")

class NegativeCError(Exception):
    def __init__(self):
        super().__init__("Ошибка: отрицательный с")


a, b, c = int(input()), int(input()), int(input())

def compute(a,b,c):
    return (a/b)+c**0.5

try:
    res = compute(a,b,c)
except ZeroDivisionError:
    print("Ошибка: деление на ноль")
except ValueError:
    print("Ошибка: некорректные данные")
except NegativeCError as e:
    print(e)
else:
    print(f"Результат: {res}")
finally:
    print("Завершили вычисление")


def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

n = int(input())
for i in even_numbers(n):
    print(i)


def gen_fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

n = int(input())
for i in gen_fibonacci(n):
    print(i)



nums = [1, 2, 3, 4, 5, 6, 7, 8]

print(*(nums[i] for i in range(len(nums)) if  i % 2 == 0), sep='\n')


def gen_range(start, end):
    for i in range(start, end):
        yield i



def gen_symbols():
    yield '@'
    yield '#'
    yield '%'

def chain():
    yield from gen_range(1, 4)
    yield from gen_symbols()


for item in chain():
    print(item)

@dataclass
class User:
    name: str
    age: int


u1, a1, u2, a2 = input(), int(input()), input(), int(input())

u1 = User(u1, a1)
u2 = User(u2, a2)

print(u1 == u2)


class OrderStatus(enum.Enum):
    NEW = 1
    PAID = 2
    SHIPPED = 3


def print_status(status: OrderStatus):
    print(f"Статус заказа: {status.name}")

print_status(OrderStatus.NEW)


class Playable(Protocol):
    def play(self):
        ...

class MusicTrack:
    def __init__(self, title: str):
        self.title = title

    def play(self):
        print(f"Играет трек: {self.title}")

class Video:
    def __init__(self, title: str):
        self.title = title

    def play(self):
        print(f"Воспроизводится видео: {self.title}")

def play_all(items: list[Playable]):
    for item in items:
        item.play()

t, v = input(), input()
t = MusicTrack(t)
v = Video(v)

play_all([t, v])


class Drawable(ABC):
    @abstractmethod
    def draw(self):
        pass

class Square(Drawable):
    def draw(self):
        print("Рисую квадрат")

class Triangle(Drawable):
    def draw(self):
        print("Рисую треугольник")

s = Square()
t = Triangle()

s.draw()
c.draw()