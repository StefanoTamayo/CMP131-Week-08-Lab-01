# Stefano Tamayo
# CMP-131
# Week 8
# Lab 1
# Increasing and Decreasing Loop Patterns
# 11/29/26

print("Increasing and Decreasing Plus-Sign Patterns")
print()
print("Pattern A")
for i in range(1, 11):
    for j in range(i):
        print("+", end="")
    print()
print()
print("Pattern B")
for i in range(10, 0, -1):
    for j in range(i):
        print("+", end="")
    print()