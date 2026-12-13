import random
items=['rock', 'paper', 'scissor']

computer=random.choice(items)

user=input("Rock, paper or scissor ?: ").lower()

print("Computer chooses", computer)

if(user==computer):
    print("MATCH DRAW")
elif(user=="rock" and computer=="scissor"):
    print("user wins")
elif(user=="paper" and computer=="rock"):
    print("user wins")
elif(user=="scissor" and computer=="paper"):
    print("user wins")

else:
    print("computer wins")