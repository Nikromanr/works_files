def sort_words(input_filename="words.txt"):
    try:
        with open(input_filename, 'r', encoding='utf-8') as f:
            words = [line.strip() for line in f if line.strip()]

        if not words:
            print("Файл со словами пуст.")
            return

        print(f"Прочитано {len(words)} слов.")

        sorted_alpha = sorted(words)
        with open("sorted_alphabetically.txt", 'w', encoding='utf-8') as f:
            f.write("\n".join(sorted_alpha))
        print("Слова по алфавиту сохранены в 'sorted_alphabetically.txt'.")

        sorted_by_len = sorted(words, key=len)
        with open("sorted_by_length.txt", 'w', encoding='utf-8') as f:
            f.write("\n".join(sorted_by_len))
        print("Слова по длине сохранены в 'sorted_by_length.txt'.")

        sorted_reverse = sorted(words, reverse=True)
        with open("sorted_reverse.txt", 'w', encoding='utf-8') as f:
            f.write("\n".join(sorted_reverse))
        print("Слова в обратном порядке сохранены в 'sorted_reverse.txt'.")

    except FileNotFoundError:
        print(f"Ошибка: Файл '{input_filename}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    sort_words()