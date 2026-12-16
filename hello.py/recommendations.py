def main():
    difficulty = input("Difficulty or casual")
    if not difficulty == "Difficult" and difficulty == "casual":
        print("You have selected casual mode.")

              
    if difficulty == "Difficult" and difficulty != "casual":
        player1 = input("Player 1: ")
        player2 = input("Player 2: ")
        if player1 == "rock" and player2 == "scissors":
            print("Player 1 wins!")        
            
    if player1 == "scissors" and player2 == "paper":
        print("Player 1 wins!")
    elif player1 == "paper" and player2 == "rock":
        print("Player 1 wins!")
    elif player2 == "rock" and player1 == "scissors":
        print("Player 2 wins!")
    elif player2 == "scissors" and player1 == "paper":
        print("Player 2 wins!")

main()