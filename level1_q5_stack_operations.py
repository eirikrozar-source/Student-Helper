# ==========================================================================
# Course: Data Structures
# Level: Level 1 - Arrays & Stacks
# Question: Stack Operations
# Description:
# Given operations e.g. push 5, push 9, pop. Print the element at the top of the stack.
# ==========================================================================

# --- Boilerplate / Starter Code ---
# # Write stack actions
# stack = []
# # Read inputs and push/pop
# 

# --- Solution Code ---
stack = []
for action in input().split(","):
    parts = action.strip().split()
    if parts[0] == "push":
        stack.append(parts[1])
    elif parts[0] == "pop" and stack:
        stack.pop()
print(stack[-1] if stack else "Empty")