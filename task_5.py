try:
    words = []

    with open('../resource/words.txt', 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                words.append(line.strip())

    if not words:
        print("файл пуст")
    else:
        sort = sorted(words)
        sortlen = sorted(words, key=len)
        sortrev = sorted(words, reverse=True)

        with open('sorted_alphabetically.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(sort))

        with open('sorted_by_length.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(sortlen))

        with open('sorted_reverse.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(sortrev))

        print("результаты разсортированы и сохранены по файлам")

except FileNotFoundError:
    print("файла words.txt нет")