try:
    word = input("введите искомое слово: ").strip()

    if not word:
        print("ничего не было введено")
    else:
        with open('../resource/text.txt', 'r', encoding='utf-8') as file:
            lines = file.readlines()

        foundl = []
        count = 0

        for num, line in enumerate(lines, 1):
            wcount = line.lower().count(word.lower())

            if wcount > 0:
                foundl.append(num)
                count += wcount

        with open('search_results.txt', 'w', encoding='utf-8') as f:
            f.write(f"информация о слове '{word}' в файле text.txt\n")

            if count > 0:
                f.write("a. слово найдено\n")
                f.write(f"b. слово '{word}' в файле встречается {count} раз\n")
                f.write(f"c. строки где встречается: {', '.join(map(str, foundl))}\n")
            else:
                f.write("слово не найдено\n")

        print("результат сохранён в файле search_results.txt")

except FileNotFoundError:
    print("файла text.txt нету")
except Exception as e:
    print(f"ошибка {e}")