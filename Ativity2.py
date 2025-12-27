import random
while True:
    possible_actions=["rock","paper","sccisor"]
    user_actions=input("choose one of them - rock,paper,sccisor:")
    computer_action=random.choice(possible_actions)
    print("you chose",user_actions)
    print("computer chose",computer_action)
    if user_actions==computer_action:
        print("it is a tie")
    elif user_actions=="rock":
        if computer_action=="paper":
           print("you lose")
        else:
           print("you win")
    elif user_actions=="paper":
        if computer_action=="sccisor":
           print("you lose")
        else:
           print("you win")
    elif user_actions=="sccisor":
        if computer_action=="rock":
           print("you lose")
        else:
           print("youe win")
    play_again=input("do you want to play again:(y/n)")
    if play_again!="y":
        break



    

    

