import os

# Function to read a file and write a modified version
def modify_file_content(input_file):
    try:
        # Read the content of the input file
        with open(input_file, 'r') as infile:
            content = infile.read()
        
        # Example modification: convert content to uppercase
        modified_content = content.upper()
        
        # Generate output filename automatically
        base, ext = os.path.splitext(input_file)
        output_file = f"{base}_modified{ext}"
        
        # Write the modified content to the new file
        with open(output_file, 'w') as outfile:
            outfile.write(modified_content)
        
        print(f"Modified content has been written to '{output_file}' successfully!")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except IOError:
        print(f"Error: Cannot read '{input_file}' or write to output file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Main program
if __name__ == "__main__":
    # Ask the user for the filename
    input_filename = input("Enter the filename to read: ").strip()
    
    # Call the function
    modify_file_content(input_filename)
