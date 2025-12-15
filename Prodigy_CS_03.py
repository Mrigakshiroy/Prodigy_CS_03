import re

def check_password_strength(password):
    strength = 0
    feedback = []

    # Criteria checks
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Make the password at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter (A–Z).")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter (a–z).")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("Include at least one number (0–9).")

    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\",.<>/?\\|`~]", password):
        strength += 1
    else:
        feedback.append("Include at least one special character (e.g. @, #, $, %, !).")

    # Rating
    if strength == 5:
        rating = "Strong"
    elif strength == 4:
        rating = "Good"
    elif strength == 3:
        rating = "Moderate"
    else:
        rating = "Weak"

    return rating, feedback


# ===== MAIN PROGRAM =====
print("=== Password Strength Checker ===")
password = input("Enter a password to check: ")

rating, feedback = check_password_strength(password)

print("\nPassword strength:", rating)

if feedback:
    print("\nSuggestions to improve:")
    for tip in feedback:
        print("-", tip)
else:
    print("Your password looks strong!")
