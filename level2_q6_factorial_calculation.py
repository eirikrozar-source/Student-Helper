# ==========================================================================
# Course: Python Foundations
# Level: Level 2 - Lists & Loops
# Question: Factorial Calculation
# Description:
# Calculate the factorial of a given integer N.
# 
# Example:
# Input: 5
# Output: 120
# ==========================================================================

# --- Boilerplate / Starter Code ---
# n = int(input())
# # Print N factorial
# 

# --- Solution Code ---
n = int(input())
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)