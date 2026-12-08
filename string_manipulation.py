# Student Name:Jordan Cabrera
# Course: CMP 131
# Week: 12
# Lab: 1
# Assignment: String Manipulation
# Date:
print("String Manipulations")
userSentence=input("Enter a sentence or phrase:")
if userSentence.strip()=="":
    print("Invalid- Enter a sentece or phrase")
    userSentece=input("Enter a sentence or phrase:")
sentence=userSentece.strip()
print("Original String:",userSentence)
print("Stripped string:", sentence)
