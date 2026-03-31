try:
    with open('../resource/input.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()

    lcount = len(lines)

    wcount = 0
    for line in lines:
        words = line.split()
        wcount += len(words)

    with open('statistics.txt', 'w', encoding='utf-8') as outputfile:
        outputfile.write(f"строки: {lcount}\n")
        outputfile.write(f"слов: {wcount}\n")

    print("результат сохранён в файле statistics.txt")

except FileNotFoundError:
    print("файла input.txt нету")
except Exception as e:
    print(f"ошибка {e}")