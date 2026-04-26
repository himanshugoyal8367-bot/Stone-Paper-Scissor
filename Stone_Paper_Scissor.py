import random
import utils

def stone_paper_scissor():
    while True:
        key = ["stone", "scissor", "paper"]
        print("\n\t================Stone - Paper - Scissors Game===============\n")
        print("===================\nType Stone")
        print("===================\nType Paper")
        print("===================\nType Scissor")
        print("===================\nType score to see scores")
        print("===================\nType exit to stop\n===================\n")
        choice = (input("Enter your choice you want: "))
        if choice == "score":
            wins, losses = utils.get_score()
            print("\nYour Scores:")
            print("You wins:", wins)
            print("You lost:", losses)
            continue
        elif choice.lower() == "exit":
            print("\nExiting the stone-paper-scissor game...\n")
            break
        elif choice in key:
            computer = random.choice(key)
            print("You chose:", choice.title())
            print("Computer choice:", computer.title())
            if choice == computer:
                print("No Winner! Game tied")
            elif (choice == "stone" and computer =="scissor") or (choice == "paper" and computer == "stone" ) or (choice == "scissor" and computer == "paper"):
                print("You Win!")
                utils.update_wins()
            else:
                print("Computer Wins!")
                utils.update_losses()
        else:
            print("Invalid choice! Try again")
stone_paper_scissor()