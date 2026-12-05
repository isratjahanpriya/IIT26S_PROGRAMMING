def read_file(filename: str) -> str:
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def main() -> None:
    print("Program starting.")
    print("This program can read a file.")
    filename = input("Insert filename: ")

    content = read_file(filename)

    print(f'#### START "{filename}" ####')
    print(content)
    print(f'#### END "{filename}" ####')
    print("Program ending.")


main()