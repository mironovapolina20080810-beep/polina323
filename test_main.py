import unittest
from main import get_menu, get_greeting, get_error_message, add_task

class TestTaskManager(unittest.TestCase):
    def test_greeting(self):
        self.assertIn("Добро пожаловать", get_greeting())

    def test_menu_contains_items(self):
        menu = get_menu()
        self.assertIn("Показать задачи", menu)
        self.assertIn("Добавить задачу", menu)
        self.assertIn("Выход", menu)

    def test_add_task(self):
        tasks = []
        add_task(tasks, "Сделать практику")
        self.assertEqual(tasks, ["Сделать практику"])

    def test_add_empty_task(self):
        tasks = []
        with self.assertRaises(ValueError):
            add_task(tasks, "   ")

    def test_error_message(self):
        self.assertIn("Ошибка", get_error_message())

if __name__ == "__main__":
    unittest.main()



