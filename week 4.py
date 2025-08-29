def modify_file_content(text):
    """Modify content (example: convert to uppercase)."""
    return text.upper()

def file_read_write():
    # Ask user for the filename
    filename = input("Enter the filename to read: ")

    try:
        # Try reading the file
        with open(filename, "r") as file:
            content = file.read()
        
        # Modify the content
        modified_content = modify_file_content(content)

        # Write to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"Modified file has been saved as: {new_filename}")

    except FileNotFoundError:
        print("Error: The file was not found. Please check the filename and try again.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
file_read_write()
