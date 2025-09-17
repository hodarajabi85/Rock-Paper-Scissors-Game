"""
Author: Hoda Rajabi
Date created: 13/08/2025
Description: Rock Paper Scissors game
"""

import random  # Import random module to let the computer choose randomly


class RockPaperScissors:
    def __init__(self, name):
        self.name = name  # Store the player's name
        self.choices = ["rock", "paper", "scissors"]  # Possible choices in the game
        
    def get_player_choice(self):
        # Ask the player for their choice until a valid input is given
        while True:
            user_choice = input(f"{self.name} Please enter your choice {self.choices}: or 'q' to quit. You got this!").strip().lower()
            if user_choice in self.choices:
                return user_choice  # Return the player's valid choice
            elif user_choice == "q":
                print("👋 Thank you for playing! I hope you had fun. Have a wonderful day! 💛")
                return False  # User quit the round
            else:
                print(f"❌ That is not a valid choice. Please choose from {self.choices}.")  # Warn if invalid

    def get_computer_choice(self):
        # Randomly select a choice for the computer
        return random.choice(self.choices)

    def decide_winner(self, user_choice, computer_choice):
        # Determine the winner based on the choices
        if user_choice == computer_choice:
            return "🤝 It's a tie!"  # It's a tie if both choices are the same

        # Define winning combinations for the player
        winner_combinations = [
            ("rock", "scissors"),
            ("paper", "rock"),
            ("scissors", "paper"),
        ]

        if (user_choice, computer_choice) in winner_combinations:
            return "🎉 Congratulations! You win!"  # Player wins
        else:
            return "💻 The computer wins this round!"  # Computer wins

    def play(self):
        # Play one round of the game
        user_choice = self.get_player_choice()  # Get player's choice
        computer_choice = self.get_computer_choice()  # Get computer's choice
        winner_msg = self.decide_winner(user_choice, computer_choice)  # Decide the winner

        # Show the results
        print(f"\nYour choice: {user_choice} \n")  # Display player's choice
        print(f"Computer's choice: {computer_choice}\n")  # Display computer's choice
        print(winner_msg)  # Display the result


if __name__ == "__main__":
    print("👋 Welcome to Rock-Paper-Scissors!")  # Welcome message
    player_name = input("Please enter your name: ").strip() or "Player"  # Ask for player's name
    game = RockPaperScissors(player_name)  # Create a game instance

    # Main game loop
    while True:
        game.play()  # Play a round
        # Ask if the player wants to play again
        play_again = input("Would you like to play again? (Press Enter for yes, or type 'q' to quit): ").strip().lower()
        if play_again == "q":  # Exit if 'q' is entered
            print("👋 Thank you for playing. Goodbye!")  # Goodbye message
            break
