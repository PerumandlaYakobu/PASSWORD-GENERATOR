print("welcome to tip calculator")
bill = int(input("what was your total bill:"))
tip = int(input("how much tip would you like to give"))
bill= (tip/100) + bill
nop =int(input("how many people to split the bill?"))
single = bill/nop
print(F"each person should pay {single}")