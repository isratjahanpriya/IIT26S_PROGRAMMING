SEPARATOR = ";"


def read_values(filename: str) -> str:
    values = ""
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            number = line.strip()
            if number != "":
                if values != "":
                    values += SEPARATOR
                values += number
    return values


def analyse_numbers(values: str) -> str:
    number_list = values.split(SEPARATOR)
    count = len(number_list)
    total = 0
    greatest = int(number_list[0])

    for item in number_list:
        number = int(item)
        total += number
        if number > greatest:
            greatest = number

    average = total / count

    return f"{count}{SEPARATOR}{total}{SEPARATOR}{greatest}{SEPARATOR}{average:.2f}"


def format_report(filename: str, results: str) -> str:
    report = f'File "{filename}" results:\n'
    report += f"Count{SEPARATOR}Sum{SEPARATOR}Greatest{SEPARATOR}Average\n"
    report += results + "\n"
    return report


def main() -> None:
    print("Program starting.")
    filename = input("Insert filename: ").strip()

    values = read_values(filename)
    results = analyse_numbers(values)
    report = format_report(filename, results)

    print("#### Number analysis - START ####")
    print(report)
    print("#### Number analysis - END ####")
    print("Program ending.")


main()