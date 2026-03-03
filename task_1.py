def count_lines_and_words(input_filename="input.txt", output_filename="statistics.txt"):
    try:
        with open(input_filename, 'r', encoding='utf-8') as infile:
            lines = infile.readlines()

        line_count = len(lines)
        word_count = 0

        for line in lines:
            words = line.split()
            word_count += len(words)

        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.write(f"Количество строк: {line_count}\n")
            outfile.write(f"Количество слов: {word_count}\n")

        print(f"Статистика успешно записана в файл '{output_filename}'.")
        print(f"Найдено строк: {line_count}, слов: {word_count}")

    except FileNotFoundError:
        print(f"Ошибка: Файл '{input_filename}' не найден.")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")

if __name__ == "__main__":
    count_lines_and_words()