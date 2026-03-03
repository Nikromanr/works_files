def merge_files(file_list, output_filename="combined.txt"):
    try:
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            for i, filename in enumerate(file_list):
                try:
                    with open(filename, 'r', encoding='utf-8') as infile:
                        content = infile.read()
                        outfile.write(content)

                        if i < len(file_list) - 1:
                            outfile.write("\n---===---\n")

                    print(f"Файл '{filename}' успешно добавлен.")

                except FileNotFoundError:
                    print(f"Предупреждение: Файл '{filename}' не найден. Пропускаем.")
                    if i < len(file_list) - 1:
                        outfile.write(f"\n---=== Файл {filename} отсутствует ===---\n")

        print(f"\nВсе доступные файлы объединены в '{output_filename}'.")

    except Exception as e:
        print(f"Произошла ошибка при записи в выходной файл: {e}")

if __name__ == "__main__":
    files_to_merge = ["file1.txt", "file2.txt", "file3.txt"]
    merge_files(files_to_merge)