import math
import string

def analyze_password(password):
    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    charset_size = 0
    if any(char.islower() for char in password):
        charset_size += 26
    if any(char.isupper() for char in password):
        charset_size += 26
    if any(char.isdigit() for char in password):
        charset_size += 10
    if any(char in string.punctuation for char in password):
        charset_size += len(string.punctuation)

    entropy = len(password) * math.log2(charset_size) if charset_size else 0

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    print("\nPassword Strength Analysis")
    print("--------------------------")
    print("Password length:", len(password))
    print("Strength:", strength)
    print("Estimated entropy:", round(entropy, 2), "bits")
    print("\nSuggestions:")

    if suggestions:
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("No basic improvements suggested.")


if __name__ == "__main__":
    sample_password = "CyberSecure@2026"
    analyze_password(sample_password)
