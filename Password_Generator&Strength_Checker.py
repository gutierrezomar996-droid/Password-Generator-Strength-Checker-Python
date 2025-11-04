# -*- coding: utf-8 -*-
"""
Created on Sat Nov  1 15:33:32 2025

@author: Owner
"""

import string
import random

def generate_password(length=12, use_uppercase= True, use_numbers= True, use_symbols= True):
    characters = string.ascii_lowercase
   
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for i in range(length))
    return password
      

def check_password_strength(password):
    length = len(password)
    has_lowercase = any(c.islower() for c in password)
    has_uppercase = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score = sum([has_lowercase, has_uppercase, has_digit, has_symbol])

    if length >= 12 and score == 4:
        return "Strong Password"
    elif length >= 8 and score >= 3:
        return "Medium Password"
    else:
        return "Weak Password"
    

# Main program
def main():
    
    print("--- Password Generator & Strength Checker ---")
    choice = input("Would you like to create your own password (yes or no)? ").lower()
    if choice == "yes" or choice == "y":
        own_password = input("Enter your own password: ")
        
        strength = check_password_strength(own_password)
        print(f"\nYour Password: {own_password}")
        print(f"Password Strength: {strength}")
       
    else:
        print("-- Generate Password--")
        length = int(input("Enter password length: "))
        use_uppercase = input("Include uppercase letters? (yes or no): ").lower() == 'yes'
        use_numbers = input("Include numbers? (yes or no): ").lower() == 'yes'
        use_symbols = input("Include symbols? (yes or no): ").lower() == 'yes'
        
        password = generate_password(length, use_uppercase, use_numbers, use_symbols)
        strength = check_password_strength(password)


        print(f"\nGenerated Password: {password}")
        print(f"Password Strength: {strength}")


main()