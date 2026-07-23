# ==========================================================================
# Course: Python Foundations
# Level: Level 4 - OOP Principles
# Question: Class Definition
# Description:
# Define a class named Rectangle with width and height properties, and a method get_area(). Read side dimensions and print calculated area.
# ==========================================================================

# --- Boilerplate / Starter Code ---
# class Rectangle:
#     def __init__(self, w, h):
#         self.w = w
#         self.h = h
#     # Add area method
# 
# vals = [int(x) for x in input().split()]
# r = Rectangle(vals[0], vals[1])
# print(r.get_area())

# --- Solution Code ---
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def get_area(self):
        return self.w * self.h

vals = [int(x) for x in input().split()]
r = Rectangle(vals[0], vals[1])
print(r.get_area())