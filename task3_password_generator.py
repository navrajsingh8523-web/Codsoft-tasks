"""
Task 3: Password Generator
Generates a random password of a user-chosen length and complexity.
Uses the `secrets` module, which is designed for security-sensitive randomness.
"""

import random
import secrets
import string


def generate_password(length, use_upper, use_digits, use_symbols):
    """Build a random password that includes at least one character from each selected group."""
    pools = [string.ascii_lowercase]
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(string.punctuation)

    all_chars = "".join(pools)

    # Guarantee at least one character from every selected group...
    password_chars = [secrets.choice(pool) for pool in pools]
    # ...then fill the remaining positions from the combined pool.
    password_chars += [secrets.choice(all_chars) for _ in range(length - len(pools))]

    # Shuffle so the guaranteed characters are not always at the start.
    random.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def ask_yes_no(question):
    return input(f"{question} (y/n): ").strip().lower() == "y"


def ask_length(minimum):
    while True:
        try:
            length = int(input("Enter the desired password length: "))
            if length >= minimum:
                return length
            print(f"The length must be at least {minimum} for the selected options.")
        except ValueError:
            print("Please enter a whole number.")


def main():
    print("=========== PASSWORD GENERATOR ===========")

    while True:
        use_upper = ask_yes_no("Include uppercase letters?")
        use_digits = ask_yes_no("Include numbers?")
        use_symbols = ask_yes_no("Include symbols?")

        # Minimum length = one character from each group (lowercase always included).
        minimum = 1 + use_upper + use_digits + use_symbols
        length = ask_length(minimum)

        password = generate_password(length, use_upper, use_digits, use_symbols)
        print(f"\nYour generated password: {password}")

        if not ask_yes_no("\nGenerate another password?"):
            print("Stay safe! Goodbye.")
            break


if __name__ == "__main__":
    main()
