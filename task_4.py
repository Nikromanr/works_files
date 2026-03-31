try:
    alf_RU = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯАБВ"

    with open('../resource/secret.txt', 'r', encoding='utf-8') as f:
        caesar = f.read()

    itog = ""
    for i in caesar.upper():
        mes = alf_RU.find(i)
        nmes = mes + 3
        if i in alf_RU:
            itog += alf_RU[nmes]
        else:
            itog += i

    with open('encrypted.txt', 'w', encoding='utf-8') as f:
        f.write(itog.lower())

    eitog = ''
    for i in itog.upper():
        mes = alf_RU.find(i)
        nmes = mes - 3
        if i in alf_RU:
            eitog += alf_RU[nmes]
        else:
            eitog += i
    print(eitog)
    print(itog)

    with open('decrypted.txt', 'w', encoding='utf-8') as f:
        f.write(eitog.lower())

    print("шифр сохранён в файле encrypted.txt")
    print("расшифровка сохранёна в файле decrypted.txt")

except FileNotFoundError:
    print("файла secret.txt нет")