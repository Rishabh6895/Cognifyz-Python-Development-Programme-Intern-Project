import re

def check_password_strength(password):
    score = 0
    feedback = []
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Too short (needs 8+ chars)")
    
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("No uppercase letters")
    
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("No lowercase letters")
    
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("No numbers")
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("No special characters")
        
    print(f"\nPassword Score: {score}/5")
    
    if score == 5:
        print("Strength: STRONG ")
    elif score >= 3:
        print("Strength: MODERATE ")
    else:
        print("Strength: WEAK ")
        
    
    if feedback:
        print("Suggestions to improve:")
        for tip in feedback:
            print("-", tip)

if __name__ == "__main__":
    user_pass = input("Enter a password to check: ")
    check_password_strength(user_pass)
    retry = input("Do you want to check another password? (yes/no): ")
    if retry.lower() == "yes":  
        user_pass = input("Enter a password to check: ")
        check_password_strength(user_pass)