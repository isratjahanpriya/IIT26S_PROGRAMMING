def read_file(filename: str) -> str:
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def write_file(filename: str, content: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)


def main() -> None:
    print("Program starting.")
    print("This program can copy a file.")
    source_filename = input("Insert source filename: ")
    destination_filename = input("Insert destination filename: ")

    print(f"Reading file '{source_filename}' content.")
    content = read_file(source_filename)
    print("File content ready in memory.")

    print(f"Writing content into file '{destination_filename}'.")
    write_file(destination_filename, content)
    print("Copying operation complete.")

    print("Program ending.")


main()