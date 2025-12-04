import random
print("===================\nRock Paper Scissors Lizard Spock\n===================\n\n1) ✊\n2) ✋\n3) ✌️\n4) 🦎\n5) 🖖")
user = int(input("Pick a number: "))
if user == 1 :
    print("\nYou chose: ✊")
elif user == 2:
    print("\nYou chose: ✋")
elif user == 3:
    print("\nYou chose: ✌️")
elif user == 4:
    print("\nYou chose: 🦎")
elif user == 5:
    print("\nYou chose: 🖖")  
else :
    print("\nNot Valid")
    exit()

cpu = random.randint(1,5)
if cpu == 1 :
    print("CPU chose : ✊")
elif cpu == 2 :
    print("CPU chose : ✋")
elif cpu == 3 :
    print("CPU chose : ✌️")
elif cpu == 4 :
    print("CPU chose : 🦎")
elif cpu == 5 :
    print("CPU chose : 🖖")

if user == cpu :
    print("It's a tie")
elif (user == 3 and cpu == 2) or (user == 2 and cpu == 1) or (user == 1 and cpu == 4) or (user == 4 and cpu == 5) or (user == 5 and cpu == 3) or (user == 3 and cpu == 4) or (user == 4 and cpu == 2) or (user == 2 and cpu == 5) or (user == 5 and cpu == 1) or (user == 1 and cpu == 3):
    print("Player the won!")
else :
    print('CPU the won!')