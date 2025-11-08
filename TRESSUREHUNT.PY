print("WELCOME TO THE TRESSURE HUNT")
print (" you r job is to find the tressure")
c1=input('you\'re at across road."left" or "right".').lower()
if c1 == "left":
    c2= input('there is a lake you want to "swim" or "wait".').lower()
    if c2 == "wait":
        c3=input("now you aare at the house. you have to point one safe house.'red','yellow'and 'blue'.").lower()
        if c3 == 'yellow':
            print("you win!")
        else:
            print('you lose.')
    else:
        print("game over")
else:
    print("game over")


