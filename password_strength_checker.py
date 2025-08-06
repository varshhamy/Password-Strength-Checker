import re  # Import regex module to check patterns

# Function to check password strength
def check_password_strength(password):
    # Define errors based on missing character types
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*()_+]", password) is None

    # Calculate score out of 5
    errors = [length_error, digit_error, uppercase_error, lowercase_error, symbol_error]
    score = 5 - sum(errors)

    # Return strength based on score
    if score == 5:
        return "Strong"
    elif score >= 3:
        return "Moderate"
    else:
        return "Weak"

# Input from user
user_pass = input("Enter your password: ")
print("Password Strength:", check_password_strength(user_pass))