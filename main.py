import random


def generate_number(difficulty):
    if difficulty == 1:
        num = random.randrange(1, 11)

    elif difficulty == 2:
        num = random.randrange(1, 51)

    else:
        num = random.randrange(1, 101)

    return num

def check_guess(guess, number):
    if guess == number:
        return "correct"

    elif guess > number:
        return "smaller"

    else:
        return "greater"

def play_game():

    print("1 Easy (1-10)")
    print("2 Medium (1-50)")
    print("3 Hard (1-100)")

    diff = int(input("Choose the difficulty: (1-3) "))

    num = generate_number(diff)

    tentativi_usati = 0
    max_tentativi = 8

    print(f"You have {max_tentativi} attempts.")

    while tentativi_usati < max_tentativi:

        guess = int(input("Insert a number: "))
        tentativi_usati += 1

        result = check_guess(guess, num)

        if result == "correct":
            print(f"You won in {tentativi_usati} attempts!")
            break

        elif result == "smaller":
            print("Smaller!")

        else:
            print("Greater!")

    if guess != num:
        print("You lose. Game ended.")
        



play_game()