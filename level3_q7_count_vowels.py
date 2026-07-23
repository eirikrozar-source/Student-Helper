# ==========================================================================
# Course: Python Foundations
# Level: Level 3 - Functions & Scope
# Question: Count Vowels
# Description:
# Write a function that counts and returns the number of vowels (a,e,i,o,u - case insensitive) in a string.
# ==========================================================================

# --- Boilerplate / Starter Code ---
# def count_vowels(s):
#     # Return count
#     pass
# 
# print(count_vowels(input()))

# --- Solution Code ---
def count_vowels(s):
    return sum(1 for c in s.lower() if c in 'aeiou')

print(count_vowels(input()))