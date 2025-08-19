import re

def check_password_strength(password):
    # Minimum length 8
    if len(password) < 8:
        return "Weak: Password must be at least 8 characters long."
    
    # At least one digit
    if not re.search(r"\d", password):
        return "Weak: Password must contain at least one number."
    
    # At least one special character
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return "Weak: Password must contain at least one special character."
    
    # At least one uppercase letter
    if not re.search(r"[A-Z]", password):
        return "Weak: Password must contain at least one uppercase letter."
    
    return "Strong: Password meets all requirements."

# Main program
pwd = input("Enter a password: ")
print(check_password_strength(pwd))
