# test_catalog_bonus.py
# Автоматизований тест для функцій load_catalog і save_catalog

import json, os
import catalog

TEST_FILE = "test_music_catalog.json"


def teardown():
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)


# Тест 1: збереження і завантаження каталогу (roundtrip)
sample = [
    {"artist": "Океан Ельзи", "title": "Земля", "genre": "Рок", "year": 2013, "rating": 9},
    {"artist": "Go_A", "title": "Орбіта", "genre": "Електро-фолк", "year": 2023, "rating": None},
]
catalog.save_catalog(sample, TEST_FILE)
loaded = catalog.load_catalog(TEST_FILE)
assert loaded == sample, f"Очікувалось {sample}, отримано {loaded}"
print("Тест 1: збереження і завантаження каталогу — OK")

# Тест 2: завантаження за відсутності файлу
teardown()
result = catalog.load_catalog(TEST_FILE)
assert result == [], f"Очікувався порожній список, отримано {result}"
print("Тест 2: завантаження при відсутньому файлі — OK")

# Тест 3: завантаження пошкодженого файлу
with open(TEST_FILE, "w", encoding="utf-8") as f:
    f.write("{не валідний json")
result = catalog.load_catalog(TEST_FILE)
assert result == [], f"Очікувався порожній список, отримано {result}"
print("Тест 3: завантаження пошкодженого файлу даних — OK")

teardown()
print("\nУсі тести пройдено успішно.")
