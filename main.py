def get_greeting():
    return "Добро пожаловать в менеджер задач!"

def get_error_message():
    return "Ошибка: неверный ввод.  пожалуйста Введите число от 1 до 4."

def get_menu():
    return (
        "1. Показать задачи\n"
        "2. Добавить задачу\n"
        "3. Выход\n"
        "4. Помощь"
    )

def add_task(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError("Название задачи не может быть пустым")
    tasks.append(title)
    return tasks

def run_menu():
    tasks = []
    print(get_greeting())
    while True:
        print("\n" + get_menu())
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            if not tasks:
                print("Список задач пуст.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
        elif choice == "2":
            title = input("Введите задачу: ")
            try:
                add_task(tasks, title)
                print("Задача добавлена.")
            except ValueError as e:
                print(e)
        elif choice == "3":
            print("Работа программы успешно завершена. До встречи!")
            break
        elif choice == "4":
            print("Помощь: 1 - список задач, 2 - добавить задачу, 3 - выход")
        else:
            print(get_error_message())

if __name__ == "__main__":
    run_menu()





