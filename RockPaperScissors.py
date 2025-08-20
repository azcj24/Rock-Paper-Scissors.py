import random   

choices = {"r" : "rock",
           "p" : "paper",
           "s" : "scissors"
}

player_score = 0
computer_score = 0

while True:
    if player_score == 3 or computer_score == 3:
        break

    print("")
    player_choice = input("Enter...\nr for rock,\np for paper,\ns for scissors:\n\n ")
    computer_choice = random.choice("rps")
    print("")

    if player_choice not in choices:
        print("Try Again, Invalid choice")
        continue

    print(f"You chose {choices.get(player_choice)}.")
    print(f"Computer chose {choices.get(computer_choice)}.")
    print("")
    
    if (player_choice == "r" and computer_choice == "s") or\
        (player_choice == "p" and computer_choice == "r") or\
        (player_choice == "s" and computer_choice == "p"):
        print("You win")
        player_score += 1
        print(f"Your score is {player_score}, and computer score is {computer_score}")
    elif player_choice == computer_choice:
        print("It's a tie")
        print(f"Your score is {player_score}, and computer score is {computer_score}")
    else:
        print("Computer wins")
        computer_score += 1
        print(f"Your score is {player_score}, and computer score is {computer_score}")
    
    
        
        

