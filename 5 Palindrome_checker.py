def palindrome_chekr():
    word = input("Enter a word: ")
    rev_word = word[::-1]
    if word == rev_word:
        print(f"{word} is a palindrome.")
    else:
        print(f"{word} is not a palindrome.")
palindrome_chekr()
another = input("Do you want to check another word? (yes/no): ")
if another.lower()=="yes":
    palindrome_chekr()
else:
    print("Thank you for using the Palindrome Checker.")