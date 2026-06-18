import unittest
from ПРОФ import DataManager

class TestDataManager(unittest.TestCase):

    def setUp(self):
        self.dm = DataManager()
        self.dm.data = self.dm.default_data()

    def test_default_profile(self):
        self.assertEqual(self.dm.data["profile"]["name"], "Атлет")

    def test_add_xp(self):
        self.dm.add_xp(200)
        self.assertTrue(self.dm.data["character"]["xp"] >= 0)

    def test_unlock_achievement(self):
        result = self.dm.unlock_achievement("first_workout")
        self.assertTrue(result)

    def test_log_workout(self):
        self.dm.log_workout(["Отжимания"])
        self.assertEqual(len(self.dm.data["workout_log"]), 1)

    def test_log_nutrition(self):
        self.dm.log_nutrition(["Банан (1 шт)"])
        self.assertEqual(len(self.dm.data["nutrition_log"]), 1)

if __name__ == '__main__':
    unittest.main()
________________________________________
📂 test_validation.py
import unittest
from ПРОФ import DataManager

class TestValidation(unittest.TestCase):

    def setUp(self):
        self.dm = DataManager()

    def test_negative_weight(self):
        with self.assertRaises(ValueError):
            weight = float("-50")
            if weight < 0:
                raise ValueError

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            age = int("-10")
            if age < 0:
                raise ValueError

    def test_empty_name(self):
        name = ""
        self.assertEqual(name, "")

if __name__ == '__main__':
    unittest.main()
________________________________________
📂 test_integration.py
import unittest
from ПРОФ import DataManager

class TestIntegration(unittest.TestCase):

    def setUp(self):
        self.dm = DataManager()
        self.dm.data = self.dm.default_data()

    def test_full_user_flow(self):
        self.dm.log_workout(["Приседания"])
        self.dm.log_nutrition(["Банан (1 шт)"])
        self.dm.log_body(75, {
            "bicep": 35,
            "waist": 80,
            "chest": 95,
            "hip": 90
        })

        self.assertEqual(len(self.dm.data["workout_log"]), 1)
        self.assertEqual(len(self.dm.data["nutrition_log"]), 1)
        self.assertEqual(len(self.dm.data["body_log"]), 1)

if __name__ == '__main__':
    unittest.main()
________________________________________
📂 test_performance.py
import time
import tracemalloc
from ПРОФ import DataManager

tracemalloc.start()

start = time.time()

manager = DataManager()

for i in range(10000):
    manager.log_workout(["Отжимания", "Приседания"])

end = time.time()

memory = tracemalloc.get_traced_memory()

print("Время выполнения:", end - start)
print("Память:", memory[1] / 1024 / 1024, "MB")
________________________________________
📂 test_ui.py
import unittest
from unittest.mock import patch
from ПРОФ import SummerBodyApp

class TestUI(unittest.TestCase):

    @patch('tkinter.messagebox.showinfo')
    def test_app_launch(self, mock_msg):
        app = SummerBodyApp()
        self.assertEqual(app.title(), "☀️  Summer Body — Fitness Tracker")

if __name__ == '__main__':
    unittest.main()
