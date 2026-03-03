def search_word_in_file(word, input_filename="text.txt", output_filename="search_results.txt"):
    try:
        with open(input_filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        occurrences = 0
        line_numbers = []

        for i, line in enumerate(lines, start=1):
            words = line.split()
            count_in_line = words.count(word)
            if count_in_line > 0:
                occurrences += count_in_line
                line_numbers.append(i)

        result_lines = []
        if occurrences > 0:
            result_lines.append(f"Слово '{word}' найдено.")
            result_lines.append(f"Количество вхождений: {occurrences}")
            result_lines.append(f"Встречается в строках: {', '.join(map(str, line_numbers))}")
        else:
            result_lines.append(f"Слово '{word}' не найдено.")

        print("\n".join(result_lines))

        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.write("\n".join(result_lines))

        print(f"\nРезультаты поиска сохранены в '{output_filename}'.")

    except FileNotFoundError:
        print(f"Ошибка: Файл '{input_filename}' не найден.")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")

if __name__ == "__main__":
    word_to_search = input("Введите слово для поиска: ").strip()
    if word_to_search:
        search_word_in_file(word_to_search)
    else:
        print("Слово не может быть пустым.")