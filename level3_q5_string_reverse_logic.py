# ==========================================================================
# Course: Python Foundations
# Level: Level 3 - Functions & Scope
# Question: String Reverse Logic
# Description:
# Write a function that accepts a string and returns it reversed.
# 
# Example:
# Input: SIET
# Output: TEIS
# ==========================================================================

# --- Boilerplate / Starter Code ---
# def reverse_string(s):
#     # Write logic
#     pass
# 
# print(reverse_string(input()))

# --- Solution Code ---
def reverse_string(s):
    return s[::-1]

print(reverse_string(input()))