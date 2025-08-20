from random import randint

def get_random_number():
    """Choice a random number between 1 and 100"""
    random_number = randint(1, 100)

    return random_number


def guess_random_number():
    """Select the number and validate it"""
    while True:
        choice = input("Guess the number between 1 and 100: ")

        try:
            choice = int(choice)

            if 1 <= choice <= 100:
                break
            else:
                print("Invalid: please enter a number between 1 and 100")
                continue
        except ValueError:
            print("Invalid: please enter a number between 1 and 100")
            continue

    return choice


# First try
# def guess_random_number():
#     """Select the number and validate it"""
#     while True:
#         choice = input("Guess the number between 1 and 100: ")
#
#         if choice.isalpha() or choice.isspace():
#             print("Please, enter a number")
#             continue
#
#         if "-" in choice:
#             print("Please, enter a number between 1 and 100")
#             continue
#
#         choice = int(choice)
#         if not 1 <= choice <= 100:
#             print("Please, enter a number between 1 and 100")
#             continue
#
#         # missing special character validation
#         break
#
#     return choice


def main():
    random_number = get_random_number()
    user_number = guess_random_number()

    while user_number != random_number:
        if user_number > random_number:
            print("Too high!")
        else:
            print("Too low!")

        user_number = guess_random_number()

    print("Congratulations! You guessed the number.")


if __name__ == "__main__":
    main()
