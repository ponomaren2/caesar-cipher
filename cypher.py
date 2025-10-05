import string

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) + shift - ascii_offset) % 26 + ascii_offset)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def main():
    print("Шифр Цезаря")
    print("1. Зашифровать")
    print("2. Расшифровать")
    choice = input("Выберите действие (1 или 2): ").strip()
    
    if choice not in ["1", "2"]:
        print("Неверный выбор.")
        return
    
    text = input("Введите текст: ").strip()
    try:
        shift = int(input("Введите сдвиг (целое число): ").strip())
    except ValueError:
        print("Ошибка: Сдвиг должен быть целым числом.")
        return
    
    if choice == "1":
        result = caesar_encrypt(text, shift)
        print(f"Зашифрованный текст: {result}")
    else:
        result = caesar_decrypt(text, shift)
        print(f"Расшифрованный текст: {result}")

if __name__ == "__main__":
    main()
