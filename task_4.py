def caesar_encrypt(text, shift=3):
    encrypted = []
    for char in text:
        if 'a' <= char <= 'z':
            encrypted.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            encrypted.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
        elif 'а' <= char <= 'я':
            encrypted.append(chr((ord(char) - ord('а') + shift) % 32 + ord('а')))
        elif 'А' <= char <= 'Я':
            encrypted.append(chr((ord(char) - ord('А') + shift) % 32 + ord('А')))
        else:
            encrypted.append(char)
    return ''.join(encrypted)

def caesar_decrypt(text, shift=3):
    return caesar_encrypt(text, -shift)

def process_files():
    input_file = "secret.txt"
    encrypted_file = "encrypted.txt"
    decrypted_file = "decrypted.txt"
    shift = 3

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            original_text = f.read()

        print("Исходный текст прочитан.")

        encrypted_text = caesar_encrypt(original_text, shift)
        with open(encrypted_file, 'w', encoding='utf-8') as f:
            f.write(encrypted_text)
        print(f"Текст зашифрован и сохранен в '{encrypted_file}'.")

        decrypted_text = caesar_decrypt(encrypted_text, shift)
        with open(decrypted_file, 'w', encoding='utf-8') as f:
            f.write(decrypted_text)
        print(f"Текст расшифрован и сохранен в '{decrypted_file}'.")

        if original_text == decrypted_text:
            print("Проверка пройдена: расшифрованный текст совпадает с исходным.")
        else:
            print("Внимание: расшифрованный текст отличается от исходного!")

    except FileNotFoundError:
        print(f"Ошибка: Файл '{input_file}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    process_files()