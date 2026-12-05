def read_names(filename: str) -> str:
    names = ""
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            name = line.strip()
            if name != "":
                if names != "":
                    names += ";"
                names += name
    return names


def analyse_names(names: str) -> str:
    name_list = names.split(";")
    count = len(name_list)

    shortest = len(name_list[0])
    longest = len(name_list[0])
    total_length = 0

    for name in name_list:
        length = len(name)
        total_length += length
        if length < shortest:
            shortest = length
        if length > longest:
            longest = length

    average = total_length / count

    report = "#### REPORT BEGIN ####\n"
    report += f"Name count - {count}\n"
    report += f"Shortest name - {shortest} chars\n"
    report += f"Longest name - {longest} chars\n"
    report += "Average name - {:.2f} chars\n".format(average)
    report += "#### REPORT END ####"
    return report


def main() -> None:
    print("Program starting.")
    print("This program analyses a list of names from a file.")
    filename = input("Insert filename to read: ").strip()

    print(f'Reading names from "{filename}".')
    names = read_names(filename)

    print("Analysing names...")
    report = analyse_names(names)
    print("Analysis complete!")

    print(report)
    print("Program ending.")


main()