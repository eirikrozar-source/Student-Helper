# ==========================================================================
# Course: Python Foundations
# Level: Level 2 - Lists & Loops
# Question: Filter Even Numbers
# Description:
# Read a space-separated integer list and print all even values space-separated.
# 
# Example:
# Input: 1 4 5 8 9
# Output: 4 8
# ==========================================================================

# --- Boilerplate / Starter Code ---
# nums = [int(x) for x in input().split()]
# # Print even values space separated
# 

# --- Solution Code ---
nums = [int(x) for x in input().split()]
evens = [str(x) for x in nums if x % 2 == 0]
print(" ".join(evens))