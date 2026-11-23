print("program starting.")
start_point = int(input("\nInsert starting point: "))
stop_point = int(input("Insert stopping point: "))
inspection_point = int(input("Insert inspection point: "))
if start_point >= stop_point :
    print("Starting point value must be less than the stopping point value.")
if not(start_point <= inspection_point <= stop_point):
    print("Inspection value must be within the range of start and stop.")
if (start_point <stop_point) and (start_point<=inspection_point<=stop_point):
     print("\nFirst loop - inspection with break: ")
     for i in range (start_point ,inspection_point):
         if i== inspection_point :
             break
         print(i, end=" ")
     print(f"\nSecond loop - inspection with continue:")
     for i in range (start_point,stop_point) :
         if i == inspection_point :
             continue
         print(i,end=" ") 
print ("\n\nProgram ending.")          
    