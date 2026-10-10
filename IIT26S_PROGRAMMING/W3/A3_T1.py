print("Program starting.")
print("Insert two integers.")
integer1=int(input("Insert first integer:"))
integer2=int(input("Insert second integer:"))
print("Comparing inserted integers.")
if integer1 == integer2:
   print("Integers are the same")
elif integer1 > integer2:
    print("First integer is greater.")
elif integer1 < integer2:
    print("Second integer is greater.")
sum =int(integer1 + integer2)
print(f"\nAdding integers together\n{integer1} + {integer2} = {sum}\n")
print("Checking the parity of the sum...")
if sum % 2 == 0:
    print("Sum is even.")
else:
    print("Sum is odd.")
print("Program ending.")    