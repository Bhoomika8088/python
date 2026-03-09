# Python program to demonstrate array (list) functions

# Create an array (list in Python)
arr = [10, 20, 30, 40, 50]

# Display original array
print("Original array:", arr)

# Append an element
arr.append(60)
print("After append:", arr)

# Insert at specific position
arr.insert(2, 25)
print("After insert at index 2:", arr)

# Remove an element by value
arr.remove(40)
print("After removing 40:", arr)

# Pop element at index
popped = arr.pop(3)
print("Popped element:", popped)
print("After pop:", arr)

# Find index of an element
print("Index of 50:", arr.index(50))

# Count occurrences
arr.extend([20, 20])
print("Count of 20:", arr.count(20))

# Sort array
arr.sort()
print("Sorted array:", arr)

# Reverse array
arr.reverse()

print("Reversed array:", arr)
