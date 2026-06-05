import requests

api_key = "822b9e94"
base_url = "http://www.omdbapi.com/"

genre_filter = None
type_filter = None

while True:
    print("\nМеню")
    print("1. Найти фильм/сериал")
    print("2. Установить фильтр по жанру")
    print("3. Установить фильтр по типу (movie/series/episode)")
    print("4. Сбросить фильтры")
    print("5. Выход")
    choice = input("Выберите пункт: ")

    if choice == "1":
        title = input("Введите название: ").strip()
        if not title:
            print("Название не может быть пустым.")
            continue

        params = {
            "apikey": api_key,
            "t": title,
            "plot": "full"
        }
        if type_filter:
            params["type"] = type_filter

        response = requests.get(base_url, params=params)

        if response.status_code == 200:
            data = response.json()
            if data["Response"] == "True":
                if genre_filter:
                    if genre_filter.lower() not in data.get("Genre", "").lower():
                        print(f"Фильм не соответствует жанру '{genre_filter}'.")
                        continue

                print(f"\nИнформация о фильме '{data['Title']}':")
                print(f"Год выпуска: {data['Year']}")
                print(f"Жанр: {data['Genre']}")
                print(f"Режиссер: {data['Director']}")
                print(f"Описание: {data['Plot']}")
                print(f"Рейтинг IMDb: {data['imdbRating']}")
                print(f"Тип: {data['Type']}")
            else:
                print(f"Фильм не найден: {data['Error']}")
        else:
            print("Не удалось получить данные о фильме. Код ошибки:", response.status_code)

    elif choice == "2":
        genre = input("Введите жанр для фильтра (например, Drama): ").strip()
        if genre:
            genre_filter = genre
            print(f"Фильтр по жанру установлен: {genre_filter}")
        else:
            print("Жанр не введён.")

    elif choice == "3":
        print("Допустимые типы: movie, series, episode")
        t = input("Введите тип: ").strip().lower()
        if t in ["movie", "series", "episode"]:
            type_filter = t
            print(f"Фильтр по типу установлен: {type_filter}")
        else:
            print("Некорректный тип.")

    elif choice == "4":
        genre_filter = None
        type_filter = None
        print("Все фильтры сброшены.")

    elif choice == "5":
        print("Выход из программы.")
        break
    else:
        print("Неверный пункт меню, попробуйте снова.")