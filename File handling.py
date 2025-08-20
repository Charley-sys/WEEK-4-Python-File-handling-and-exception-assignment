def modify_content(text):
    """
    Modify file content.
    Example: Convert text to uppercase.
    You can add more custom changes here.
    """
    return text.upper()

def main():
    # Input and output file names
    input_file = "input.txt"
    output_file = "output.txt"

    # Read the original file
    with open(input_file, "r") as f:
        content = f.read()

    # Modify the content
    modified_content = modify_content(content)

    # Write the modified content into a new file
    with open(output_file, "w") as f:
        f.write(modified_content)

    print(f"✅ File processed successfully! Modified content written to '{output_file}'")
if __name__ == "__main__":
    main()

## File handling example with error handling
# This script demonstrates how to read a file and handle potential errors.
def file_reading_main():
    # Ask the user for a filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening and reading the file
        with open(filename, "r") as f:
            content = f.read()
        print("✅ File read successfully!\n")
        print("File content:\n")
        print(content)

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read the file '{filename}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
    # Uncomment the next line to run the file reading example
    # file_reading_main()




