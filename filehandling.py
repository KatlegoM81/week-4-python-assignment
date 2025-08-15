# File Read & Write Challenge

# Define input and output filenames
input_file = "input.txt"
output_file = "output.txt"

try:
    # Open the input file for reading
    with open(input_file, "r") as file:
        content = file.read()  # Read the entire content
    
   # Modify the content (convert the content to uppercase)
    modified_content = content.upper()
    
    # Open the output file for writing
    with open(output_file, "w") as file:
        file.write(modified_content)  # Write the modified content

    print(f"Modified content has been written to {output_file}")

# This block runs if the program cannot find the file the user entered
except FileNotFoundError:
    print(f"Error: The file '{input_file}' does not exist.")

# Handles other input/output errors, runs if there is a problem writing to the file
except IOError:
    print("Error: There was a problem reading or writing the file.")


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