print("Program starting.")
print("Testing decision structures.")
Value=int(input("Insert an integer: "))
print(f"Options:\n1 - In one multi-branched decision\n2 - In multiple independent if-statements\n0 - Exit")
option=input("Your choice: ")
if option== "1":
    print("Using one multi-branched decision structure.")
    if Value >= 400 :
        Value = Value + 44
    elif Value >= 200 :
        Value = Value + 22
    elif Value >= 100 :
        Value = Value + 11
    print(f"Result is {Value}")
elif option== "2":
    print("Using multiple independent if-statements structure.")
    if Value >= 400 :
        Value = Value + 44
    if Value >= 200 :
        Value = Value + 22
    if Value >= 100 :
        Value = Value + 11
        print(f"Result is {Value}")
elif option==0:
    print("Exiting...")
else:
    print("Unknown option.")
print("\nProgram ending.")
    





