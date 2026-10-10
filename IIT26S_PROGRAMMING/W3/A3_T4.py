print("Program starting.")
print("This is a program with simple menu, where you can choose which operation the program performs.")
name=input("Before the menu, please insert your name: ")
NameBackwards=(name [::-1])
FirstChar=(name[0:1])
NameLength=(len(name))
print("\nOptions:")
print("1 - Print welcome message\n2 - Print the name backwards\n3 - Print the first character\n4 - Show the amount of characters in the name\n0 - Exit")
option = input("Your choice:")
if option=="1":
    print(f'Welcome {name}!')
elif option=="2":
    print(f'Your name backwards is"{NameBackwards}" ')
elif option=="3":
    print(f'The first character in name "{name}" is "{FirstChar}"')
elif option=="4":
    print(f'There are "{NameLength}" characters in the name "{name}"')
elif option=="0":
    print("Exiting...")
else:
    print("Unknown option.")
print(f"\nProgram ending.")
  