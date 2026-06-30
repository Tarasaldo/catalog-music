import json
import os
from datetime import datetime

DATA_FILE = "music_catalog.json"
CURRENT_YEAR = datetime.now().year



def load_catalog(path=DATA_FILE):
    """Завантажує каталог з файлу. Якщо файл відсутній або пошкоджений — повертає порожній список."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            print("Попередження: файл даних має невірний формат, починаємо з порожнього каталогу.")
            return []
    except (json.JSONDecodeError, OSError) as e:
        print(f"Попередження: не вдалося прочитати файл даних ({e}). Починаємо з порожнього каталогу.")
        return []


def save_catalog(catalog, path=DATA_FILE):
    """Зберігає каталог у файл."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(catalog, f, ensure_ascii=False, indent=2)
    except OSError as e:
        print(f"Помилка: не вдалося зберегти дані ({e}).")



def input_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Помилка: поле не може бути порожнім. Спробуйте ще раз.")


def input_year(prompt):
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print("Помилка: рік має бути додатним числом. Спробуйте ще раз.")
            continue
        year = int(raw)
        if year < 1900 or year > CURRENT_YEAR:
            print(f"Помилка: рік має бути в діапазоні 1900–{CURRENT_YEAR}.")
            continue
        return year


def input_rating(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            rating = int(raw)
        except ValueError:
            print("Помилка: оцінка має бути цілим числом від 1 до 10.")
            continue
        if rating < 1 or rating > 10:
            print("Помилка: оцінка має бути в діапазоні від 1 до 10.")
            continue
        return rating


def input_menu_choice(prompt, valid_choices):
    while True:
        raw = input(prompt).strip()
        if raw in valid_choices:
            return raw
        print(f"Помилка: невірний вибір. Доступні варіанти: {', '.join(sorted(valid_choices))}.")



def add_album(catalog):
    print("\n--- Додавання альбому ---")
    artist = input_nonempty("Виконавець: ")
    title = input_nonempty("Назва альбому: ")
    genre = input_nonempty("Жанр: ")
    year = input_year("Рік випуску: ")
    catalog.append({
        "artist": artist,
        "title": title,
        "genre": genre,
        "year": year,
        "rating": None,
    })
    save_catalog(catalog)
    print("Альбом додано та збережено.")


def print_album_row(index, album):
    rating = album["rating"] if album["rating"] is not None else "—"
    print(f"{index:>3}. {album['artist']} — «{album['title']}» | {album['genre']} | {album['year']} | Оцінка: {rating}")


def list_albums(catalog):
    print("\n--- Каталог альбомів ---")
    if not catalog:
        print("Каталог порожній.")
        return
    for i, album in enumerate(catalog, start=1):
        print_album_row(i, album)


def search_by_field(catalog, field, label):
    query = input_nonempty(f"Введіть {label} для пошуку: ").strip().lower()
    results = [(i, a) for i, a in enumerate(catalog, start=1) if query in a[field].lower()]
    print(f"\n--- Результати пошуку за {label} ('{query}') ---")
    if not results:
        print("Нічого не знайдено.")
        return
    for i, album in results:
        print_album_row(i, album)


def rate_album(catalog):
    if not catalog:
        print("Каталог порожній, нічого оцінювати.")
        return
    list_albums(catalog)
    raw = input("Введіть номер альбому для оцінки: ").strip()
    if not raw.isdigit() or not (1 <= int(raw) <= len(catalog)):
        print("Помилка: невірний номер альбому.")
        return
    index = int(raw) - 1
    rating = input_rating("Оцінка (1-10): ")
    catalog[index]["rating"] = rating
    save_catalog(catalog)
    print("Оцінку збережено.")


def delete_album(catalog):
    if not catalog:
        print("Каталог порожній, нічого видаляти.")
        return
    list_albums(catalog)
    raw = input("Введіть номер альбому для видалення: ").strip()
    if not raw.isdigit() or not (1 <= int(raw) <= len(catalog)):
        print("Помилка: невірний номер альбому.")
        return
    removed = catalog.pop(int(raw) - 1)
    save_catalog(catalog)
    print(f"Видалено: {removed['artist']} — «{removed['title']}».")


MENU = """
=== Каталог музики ===
1. Додати альбом
2. Переглянути каталог
3. Пошук за виконавцем
4. Пошук за жанром
5. Оцінити альбом
6. Видалити альбом
0. Вихід
"""


def main():
    catalog = load_catalog()
    print("Каталог музики запущено. Дані завантажено з файлу:", DATA_FILE)
    while True:
        print(MENU)
        choice = input_menu_choice("Ваш вибір: ", {"0", "1", "2", "3", "4", "5", "6"})
        if choice == "1":
            add_album(catalog)
        elif choice == "2":
            list_albums(catalog)
        elif choice == "3":
            search_by_field(catalog, "artist", "виконавцем")
        elif choice == "4":
            search_by_field(catalog, "genre", "жанром")
        elif choice == "5":
            rate_album(catalog)
        elif choice == "6":
            delete_album(catalog)
        elif choice == "0":
            print("До побачення!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nПрограму перервано користувачем.")