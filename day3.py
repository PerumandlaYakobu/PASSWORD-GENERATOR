print("welcome to pizza deliveries:")
size = input("what size do yoy want? S M or L").lower()
pepperoni = input("do yoy want?Y r N")
extra_cheese = input("do u want extraa cheese? Y r N").lower()
bill = 0
if size == "s":
    bill += 50
elif size == "m"  :
    bill += 100  
else:
    bill += 150
if pepperoni == "y":
    bill+=3  
else:
    bill = bill    
if extra_cheese == "y" :
    bill += 3      
else:
    bill = bill   
print(bill)        