# Student Name:Jordan Cabrera
# Course: CMP 131
# Week: 12
# Lab: 1
# Assignment: String Manipulation
# Date:
def main():
    print("String Manipulations")
    userSentence=input("Enter a sentence or phrase:")
    if userSentence.strip()=="":
        print("Invalid- Enter a sentece or phrase")
        userSentece=input("Enter a sentence or phrase:")
    sentence=userSentence.strip()
    print("Original String:",userSentence)
    print("Stripped string:", sentence)
    print("STRING INFORMATION")
    print("First character:", sentence[0])
    print("Last character:", sentence[-1])
    print("Number of characters:", len(sentence))
    print("STRING SLICING")
    print("First five characters:", sentence[:5])
    print("Last five characters:", sentence[-5:])
    print("Index 2 through 6:", sentence[2:7])
    print()
    print("CHANGING LETTER CASE")
    print("Uppercase:", sentence.upper())
    print("Lowercase:", sentence.lower())
    print()
    print("REPLACING TEXT")
    old_word = input("Enter the word you want to replace: ")
    new_word = input("Enter the new word: ")
    modified = sentence.replace(old_word, new_word)
    if old_word not in sentence:
        print("No matching text was found")
    print("Original sentence:", sentence)
    print("Modified sentence:", modified)
    print()
    print("SPLITTING WORDS")
    words = sentence.split()
    print("Words:", words)
    print("Number of words:", len(words))
    print()
    print("INDIVIDUAL WORDS")
    number=1
    for word in words:
        print("Word", number, "-", word)
        number = number + 1
    print("Program completed successfully!")
main()