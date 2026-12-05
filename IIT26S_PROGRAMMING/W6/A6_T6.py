LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SHIFT = 13


def shift_character(character: str, alphabets: str, shift: int) -> str:
    index = alphabets.index(character)
    new_index = (index + shift) % len(alphabets)
    return alphabets[new_index]


def cipher_text(text: str, shift: int) -> str:
    result = ""
    for character in text:
        if character in LOWER_ALPHABETS:
            result += shift_character(character, LOWER_ALPHABETS, shift)
        elif character in UPPER_ALPHABETS:
            result += shift_character(character, UPPER_ALPHABETS, shift)
        else:
            result += character
    return result


def collect_rows() -> str:
    rows = ""
    print("Collecting plain text rows for ciphering.")
    while True:
        row = input("Insert row(empty stops): ")
        if row == "":
            break
        rows += row + "\n"
    return rows


def save_file(filename: str, content: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)


def main() -> None:
    print("Program starting.")
    print()
    plain_text = collect_rows()
    ciphered = cipher_text(plain_text, SHIFT)

    print()
    print("#### Ciphered text ####")
    print(ciphered)
    print("#### Ciphered text ####")

    filename = input("Insert filename to save: ").strip()
    if filename == "":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        save_file(filename, ciphered)
        print("Ciphered text saved!")

    print("Program ending.")


main()