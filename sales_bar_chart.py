# Stefano Tamayo
# CMP-131
# Week 8
# Lab 1
# Sales Bar Chart
# 11/29/26
ast = ""
store = 5
for i in range(store):
    sales = float(input("Enter today's sales for Store " + str(i + 1) + ": "))
    while sales < 0:
        print("Error: Sales cannot be negative.")
        sales = float(input("Enter today's sales for Store " + str(i + 1) + ": "))
    sales = sales / 100
    sales = int(sales)
    ast = ast + "Store " + str(i + 1) + ": "
    for j in range(sales):
        ast = ast + "*"
    ast = ast + "\n"
print()
print("SALES BAR CHART")
print("Each * represents $100")
print(ast)