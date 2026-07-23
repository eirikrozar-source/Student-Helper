# ==========================================================================
# Course: Python Foundations
# Level: Level 3 - Functions & Scope
# Question: Define Power Function
# Description:
# Write a function power(base, exp) that returns the base raised to the exponent. Read inputs base and exp space separated and print result.
# 
# Example:
# Input: 2 5
# Output: 32
# ==========================================================================

# --- Boilerplate / Starter Code ---
# def power(base, exp):
#     # Write logic
#     pass
# 
# vals = [int(x) for x in input().split()]
# print(power(vals[0], vals[1]))

# --- Solution Code ---
def power(base, exp):
    return base ** exp

vals = [int(x) for x in input().split()]
print(power(vals[0], vals[1]))