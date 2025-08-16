# File Read & Write Challenge
# Open the input file for reading
with open("input.txt", "r") as file:
    content = file.read()  # Read the entire content

print(content)

# Open the output file for writing
with open("output.txt", "w") as file:
    content = file.write("Hello World, Python is very fun!")  # Write the modified content

print(content)


# Error Handling Lab
# Asks the user for the file they want to read
filename = input("Enter the filename to read: ")

try:
    # Open the file and read its content
    with open(filename, "r") as file:
        content = file.read()
        print(content)

# This block runs if the program cannot find the file the user entered
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")

# Handles other input/output errors, runs if there is a problem reading from the file
except IOError:
    print(f"Error: Could not read the file '{filename}'.")


