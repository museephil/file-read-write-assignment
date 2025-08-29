def modify_content(content):
    """
    Modify the file content before writing to a new file.
    For example, convert all text to uppercase.
    """
    return content.upper()


if __name__ == "__main__":
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as infile:
            data = infile.read()

        modified_data = modify_content(data)

        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_data)

        print(f"File successfully read and modified version saved as '{new_filename}'.")

    except FileNotFoundError:
        print("Error: The file was not found.")
    except PermissionError:
        print("Error: You do not have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
