def main():
    print("Program starting.")
    word = input("Insert word: ")
    print()
    frameWord(word)
    print()
    print("Program ending.")
    return None


def frameWord(PWord):
    length = len(PWord) + 4
    print("*" * length)
    print("* " + PWord + " *")
    print("*" * length)
    return None


main()
    