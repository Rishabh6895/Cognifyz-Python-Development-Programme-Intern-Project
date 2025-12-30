import re

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if re.match(pattern, email):
        return True
    else:
        return False
def main():
    user_email = input("Enter an email address to check: ")
    if is_valid_email(user_email):
        print(f"'{user_email}' is a valid email address.")
    else:
        print(f"'{user_email}' is NOT valid. Please check the format.")
if __name__ == "__main__":
    main()
retry = input("Do you want to validate another email? (yes/no): ")
if retry.lower() == "yes":
    main()
else:
    print("Thank you for using the Email Validator.")   