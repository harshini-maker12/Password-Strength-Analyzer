import re
import secrets
import string

def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score


def suggest_password():
    characters = string.ascii_letters + string.digits + "!@#$%&*"
    return ''.join(secrets.choice(characters) for _ in range(14))


print("================================")
print("   PASSWORD STRENGTH ANALYZER")
print("================================")

password = input("Enter your password: ")

strength, score = check_password(password)

print("\nPassword Strength:", strength)
print("Security Score:", score, "/ 5")

if len(password) < 8:
    print("- Use at least 8 characters.")
if not re.search(r"[A-Z]", password):
    print("- Add uppercase letters.")
if not re.search(r"[a-z]", password):
    print("- Add lowercase letters.")
if not re.search(r"[0-9]", password):
    print("- Add numbers.")
if not re.search(r"[^A-Za-z0-9]", password):
    print("- Add special characters.")

if strength != "Strong":
    print("\nSuggested Strong Password:")
    print(suggest_password())

print("\nThank you for using Password Analyzer!")