import re

def check_advanced_password(password):
    common_passwords = ["password123", "12345678", "qwertyuiop", "admin123", "password", "welcome123"]
    if password.lower() in common_passwords:
        return "Weak ❌ (Very common password! Easily guessable.)", ["Choose a less predictable password string."]

    suggestions = []
    
    if len(password) < 8:
        suggestions.append("Increase length to at least 8 characters.")
    if not re.search(r"[A-Z]", password):
        suggestions.append("Add at least one uppercase letter (A-Z).")
    if not re.search(r"[a-z]", password):
        suggestions.append("Add at least one lowercase letter (a-z).")
    if not re.search(r"[0-9]", password):
        suggestions.append("Add at least one number (0-9).")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        suggestions.append("Add at least one special character (e.g., @, #, $, %).")

    score = 5 - len(suggestions)

    if score == 5:
        return "Strong", ["Your password satisfies all security criteria."]
    elif score >= 3:
        return "Medium", suggestions
    else:
        return "Weak", suggestions

while True:
    print("\n=== Advanced Password Complexity Checker ===")
    user_password = input("Enter a password to check (or type 'exit' to quit): ").strip()

    if user_password.lower() == 'exit':
        print("Goodbye!")
        break

    if not user_password:
        print("Password cannot be empty!")
        continue

    strength, feedback = check_advanced_password(user_password)
    print(f"\nPassword Strength: {strength}")
    
    print("Security Suggestions:")
    for tip in feedback:
        print(f" - {tip}")