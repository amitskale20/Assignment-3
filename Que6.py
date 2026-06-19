# Take input from user
x = input("Enter a value: ")

# Display data type
print("Data Type:", type(x))

# Display memory address
print("Memory Address:", id(x))

# Display size in bytes
print("Size in bytes:", x.__sizeof__())