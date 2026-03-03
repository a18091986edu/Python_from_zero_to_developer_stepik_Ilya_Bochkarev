import json

def make_choice():
    return input("""
                    1. Добавить задачу
                    2. Показать задачи
                    3. Удалить задачу
                    4. Выйти
""")


def save_to_file(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def load_from_file():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def add_task():
    tasks = load_from_file()
    name, priority = input("Введите имя и приоритет задачи через пробел: ").split()
    task = {"name": name, "priority": priority}
    tasks.append(task)
    save_to_file(tasks)


def load_tasks():
    tasks = load_from_file()
    tasks.sort(key=lambda x: x["priority"])
    for i, task in enumerate(tasks):
        print(f"{i+1}. {task}")
    return tasks


def delete_task():
    tasks = load_tasks()
    index = int(input("Введите номер задачи для удаления: "))
    tasks.pop(index-1)
    save_to_file(tasks)
    print("Задача удалена")

def exit():
    print("Программа завершена")
    exit()


if __name__ == "__main__":
    while True:
        [add_task, load_tasks, delete_task, exit][int(make_choice()) - 1]()


