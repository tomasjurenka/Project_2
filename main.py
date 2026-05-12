"""
main.py: druhý projekt do Engeto Online Python Akademie

author: Tomáš Jurenka
email: jurenka-tomas@seznam.cz
"""

import random
import time

NUMBER_LENGTH = 4
BORDER_LINE = 47 * "-"
PROMPT = ">>> "


def generate_secret_number() -> str:
    """
    Generate a secret number with unique digits.

    The number has a defined length and does not start with zero.
    """
    digits = random.sample(range(10), NUMBER_LENGTH)

    if digits[0] == 0:
        digits[0], digits[1] = digits[1], digits[0]

    return "".join(map(str, digits))


def validate_guess(guess: str) -> tuple[bool, str]:
    """Validate user's guess."""
    if len(guess) != NUMBER_LENGTH:
        return False, f"Enter exactly {NUMBER_LENGTH} digits."

    if not guess.isdigit():
        return False, "You must enter digits only."

    if guess[0] == "0":
        return False, "The first digit must not be zero."

    if len(set(guess)) != NUMBER_LENGTH:
        return False, "Digits must not repeat."

    return True, ""


def get_score(secret_number: str, guess: str) -> tuple[int, int]:
    """Count bulls and cows."""
    bulls = sum(
        secret_digit == guess_digit
        for secret_digit, guess_digit in zip(secret_number, guess)
    )
    cows = sum(digit in secret_number for digit in guess) - bulls

    return bulls, cows


def plural(number: int, singular: str, plural_form: str) -> str:
    """Return the correct singular or plural word form."""
    return singular if number == 1 else plural_form


def print_intro() -> None:
    """Print the greeting and intro text."""
    print("Hi there!")
    print(BORDER_LINE)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print(BORDER_LINE)
    print("Enter a number:")
    print(BORDER_LINE)


def print_score(bulls: int, cows: int) -> None:
    """Print the score with correct singular or plural word forms."""
    print(
        f"{bulls} {plural(bulls, 'bull', 'bulls')}, "
        f"{cows} {plural(cows, 'cow', 'cows')}"
    )


def print_final_message(attempts: int, elapsed_time: int) -> None:
    """Print the final message after the correct guess."""
    minutes, seconds = divmod(elapsed_time, 60)

    print("Correct, you've guessed the right number")
    print(f"in {attempts} {plural(attempts, 'guess', 'guesses')}!")
    print(f"Time taken: {minutes} min {seconds} sec")
    print(BORDER_LINE)
    print("That's amazing!")


def main() -> None:
    """Run the Bulls and Cows game."""
    secret_number = generate_secret_number()
    attempts = 0
    start_time = time.time()

    print_intro()

    while True:
        guess = input(PROMPT).strip()
        print(BORDER_LINE)

        is_valid, message = validate_guess(guess)

        if not is_valid:
            print(f"Invalid input: {message}")
            continue

        attempts += 1
        bulls, cows = get_score(secret_number, guess)

        if bulls == NUMBER_LENGTH:
            elapsed_time = int(time.time() - start_time)
            print_final_message(attempts, elapsed_time)
            break

        print_score(bulls, cows)
        print(BORDER_LINE)


if __name__ == "__main__":
    main()