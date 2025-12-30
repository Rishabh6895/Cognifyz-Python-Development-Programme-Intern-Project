import string

with open("sample.txt", "w") as f:
    f.write("Hello world! This is a test file. Hello Python. This file is for testing.")

word_counts = {}

with open("sample.txt", "r") as file:
    text = file.read().lower()
    
    for char in string.punctuation:
        text = text.replace(char, "")
    
    words = text.split()
    
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

print("--- Word Counts ---")
for word in sorted(word_counts.keys()):
    print(word, ":", word_counts[word])