import random
print("===================\nRock Paper Scissors\n===================\n\n1) ✊\n2) ✋\n3) ✌️")
user = int(input("Pick a number: "))

if user == 1 :
    print("You chose: ✊")
elif user == 2:
    print("You chose: ✋")
elif user == 3:
    print("You chose: ✌️")
else :
    print("Not Valid")
    exit()

cpu = random.randint(1,3)
if cpu == 1 :
    print("CPU chose : ✊")
elif cpu == 2 :
    print("CPU chose : ✋")
elif cpu == 3 :
    print("CPU chose : ✌️")

if user == 1 and cpu == 2 :
    print("The CPU Won!")
elif user == 1 and cpu == 3 :
    print("The player won!")
elif user == 2 and cpu == 1:
    print("The player won!")
elif user == 2 and cpu == 3:
    print("The CPU Won!")
elif user == 3 and cpu == 1 :
    print("The CPU Won!")
elif user == 3 and cpu == 2 :
    print("The player won!")