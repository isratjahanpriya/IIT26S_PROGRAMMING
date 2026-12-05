def write_file(filename: str, first_name: str, last_name: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write(first_name + "\n")
        file.write(last_name + "\n")


def main() -> None:
    print("Program starting.")
    first_name = input("Insert first name: ")
    last_name = input("Insert last name: ")
    filename = input("Insert filename: ")

    write_file(filename, first_name, last_name)

    print("Program ending.")


main()