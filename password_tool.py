import string
import secrets
LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = string.punctuation

CONFUSING_CHARACTERS = "0Ol1"


def check_password(password):
    score = 0

    score += min(len(password) * 4, 48)

    if any(char.islower() for char in password):
        score += 13

    if any(char.isupper() for char in password):
        score += 13

    if any(char.isdigit() for char in password):
        score += 13

    if any(char in SYMBOLS for char in password):
        score += 13

    if len(password) < 8:
        score = min(score, 49)
    elif len(password) < 12:
        score = min(score, 79)

    if score < 30:
        strength = "Very Weak"
    elif score < 50:
        strength = "Weak"
    elif score < 70:
        strength = "Moderate"
    elif score < 90:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return score, strength


def generate_password(length, use_lower, use_upper,
                      use_digits, use_symbols, exclude_confusing):

    characters = ""
    password = []

    if use_lower:
        characters += LOWERCASE

    if use_upper:
        characters += UPPERCASE

    if use_digits:
        characters += DIGITS

    if use_symbols:
        characters += SYMBOLS

    if exclude_confusing:
        characters = "".join(
            char for char in characters
            if char not in CONFUSING_CHARACTERS
        )

    selected_groups = []

    if use_lower:
        selected_groups.append(
            "".join(c for c in LOWERCASE
                    if not exclude_confusing or c not in CONFUSING_CHARACTERS)
        )

    if use_upper:
        selected_groups.append(
            "".join(c for c in UPPERCASE
                    if not exclude_confusing or c not in CONFUSING_CHARACTERS)
        )

    if use_digits:
        selected_groups.append(
            "".join(c for c in DIGITS
                    if not exclude_confusing or c not in CONFUSING_CHARACTERS)
        )

    if use_symbols:
        selected_groups.append(SYMBOLS)

    if not selected_groups:
        return None

    if length < len(selected_groups):
        return None

    for group in selected_groups:
        password.append(secrets.choice(group))

    for _ in range(length - len(password)):
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def ask_yes_no(question):
    while True:
        answer = input(question).strip().lower()

        if answer in ["y", "yes"]:
            return True
        elif answer in ["n", "no"]:
            return False
        else:
            print("Please enter y or n.")


def main():
    while True:
        print("\n===== PASSWORD SECURITY TOOL =====")
        print("1. Check password strength")
        print("2. Generate secure password")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            password = input("Enter a password to check: ")

            if not password:
                print("Password cannot be empty.")
                continue

            score, strength = check_password(password)

            print("\nPassword Strength:", strength)
            print("Strength Score:", str(score) + "/100")

        elif choice == "2":
            try:
                length = int(input("Enter password length: "))

                if length <= 0:
                    print("Length must be greater than zero.")
                    continue

            except ValueError:
                print("Please enter a valid number.")
                continue

            use_lower = ask_yes_no("Include lowercase letters? (y/n): ")
            use_upper = ask_yes_no("Include uppercase letters? (y/n): ")
            use_digits = ask_yes_no("Include numbers? (y/n): ")
            use_symbols = ask_yes_no("Include symbols? (y/n): ")

            exclude_confusing = ask_yes_no(
                "Exclude confusing characters (0, O, l, 1)? (y/n): "
            )

            generated = generate_password(
                length,
                use_lower,
                use_upper,
                use_digits,
                use_symbols,
                exclude_confusing
            )

            if generated is None:
                print(
                    "Invalid selection! Choose at least one character type "
                    "and enough length for all selected types."
                )
            else:
                print("\nGenerated Password:", generated)

                score, strength = check_password(generated)
                print("Password Strength:", strength)
                print("Strength Score:", str(score) + "/100")

        elif choice == "3":
            print("Thank you for using Password Security Tool!")
            break

        else:
            print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
