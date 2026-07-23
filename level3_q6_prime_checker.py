# ==========================================================================
# Course: Python Foundations
# Level: Level 3 - Functions & Scope
# Question: Prime Checker
# Description:
# Write a function to check if a number is prime. Print True or False.
# ==========================================================================

# --- Boilerplate / Starter Code ---
# def is_prime(num):
#     # Return True or False
#     pass
# 
# print(is_prime(int(input())))

# --- Solution Code ---
def is_prime(num):
    if num < 2: return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0: return False
    return True

print(is_prime(int(input())))