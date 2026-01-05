import random

def number_guessing_game():
    # 1. Define the list of numbers (data structure)
    number_list = [1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100]
    
    secret_number = random.choice(number_list)
    
    guess = None
    attempts = 0
    
    print("guess the number")
    print(f"guess a number between {min(number_list)} and {max(number_list)}")
    
    while guess != secret_number:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("Your guess is smaller than the original number. Try again.")
            elif guess > secret_number:
                print("Your guess is higher than the original number. Try again.")
            else:
                print(f"Congratulations! You guessed the number {secret_number} correctly in {attempts} attempts.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

if __name__ == "__main__":
    number_guessing_game()