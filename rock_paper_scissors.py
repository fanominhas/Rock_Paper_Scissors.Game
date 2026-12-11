import random
print("rock, paper and scissors")
hand_gestures=["rock","paper","scissor"]
your_choice=input("enter your choice:")
final=your_choice.lower()
computer=random.choice(hand_gestures)
print("computers choice", computer)
if your_choice==computer:
    print("match is tie")
elif your_choice=="paper" and computer=="rock":
    print("you win")
elif your_choice=="scissor" and computer=="paper":
    print("you win")
elif your_choice=="rock" and computer=="scissor":
    print("you win")
else:
    print("ahh you loss")
            
        

