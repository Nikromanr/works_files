try:
    files = ['file1.txt', 'file2.txt', 'file3.txt']

    with open('combined.txt', 'w', encoding='utf-8') as combo:

        for fname in files:
            with open(fname, 'r', encoding='utf-8') as f:
                cont = f.read()

            combo.write(f"=== Содержание {fname} ===\n")
            combo.write(cont if cont else "файл пустой\n")
            combo.write("\n\n")

    print("результат сохранён в файле combined.txt")

except FileNotFoundError as e:
    print(f"файла {e.filename} нету")
except Exception as e:
    print(f"ошбка {e}")