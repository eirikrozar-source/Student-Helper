# ==========================================================================
# Course: Python Foundations
# Level: Level 2 - Lists & Loops
# Question: Fibonacci Series
# Description:
# Generate the first N numbers of the Fibonacci sequence, space-separated.
# 
# Example:
# Input: 5
# Output: 0 1 1 2 3
# ==========================================================================

# --- Boilerplate / Starter Code ---
# n = int(input())
# # Print Fibonacci values
# 

# --- Solution Code ---
n = int(input())
series = []
a, b = 0, 1
for _ in range(n):
    series.append(str(a))
    a, b = b, a + b
print(" ".join(series))