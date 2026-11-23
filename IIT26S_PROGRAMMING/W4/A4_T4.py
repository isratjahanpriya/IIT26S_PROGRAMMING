print("Program starting.")
words_list = []
while True:
    word=input("Insert word (empty stops):")
    if word == "":
        break
    words_list.append(word)
print("\nYou inserted:")
print(f"- {len(words_list)} words")
print(f"- {sum(len(word) for word in words_list)} characters")
print ("\nProgram ending.")    