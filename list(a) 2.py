# Step 1: Ask the user for the limit
limit = int(input("Enter the limit : "))

# Step 2: Collect all the values in a loop and store them
numbers = []
for i in range(limit):
    num = int(input(f"Enter value {i + 1}: "))
    numbers.append(num)

print("List :",numbers)
positive_numbers = []
for num in numbers:
    if num > 0:
        positive_numbers.append(num)
print("Positive Numbers:",positive_numbers)  
