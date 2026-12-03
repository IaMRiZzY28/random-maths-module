import random
while True:
    ua = input("choose (rock,paper,scissors): ")
    possible_actions = ["rock", "paper", "scissors"]
    computer_action = random.choice(possible_actions)
    print(f"you chose {ua}, computer chose {computer_action}")
    if ua == computer_action:
        print(f"both players selectede {ua}. it's a tie")
    elif ua == "rock":
        if computer_action == "scissors":
            print("rock smashes scissors you win!")
        else:
            print("paper covers rockyou lose.")
    elif ua == "paper":
        if computer_action == "rock":
            print("!paper win!")
        else:
            print("ezz siccsors win.")
    elif ua == "rock":
        if computer_action == "paper":
            print("paper covers rock you lose.")
        else:
            print("rock smashes scissors you win!")
        play_again = input("play again? (y/n): ")
        if play_again != "y":
            break