# Define a function that extracts gene name from a txt file when given a path to the file
import re

def extract_gene_name():
    """
    Extract the gene name from a text file.
    
    Args:
        None
    Returns:
        str: The extracted gene name.
    """
    input_path = input("Enter the path to the text file: ")
    output_path = input("Enter the path to save the gene name(Must be CSV): ")
    breakpoint()
    try:
        with open(input_path, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        raise FileNotFoundError("The specified input file was not found.")
    
    pattern = (r'(?<=gene:)[A-Za-z0-9]+(?=\sorganism:Homo sapiens)')
    matches = re.findall(pattern, content)


    if not matches:
        return 'No gene patterns found'

    try:
        with open(output_path, 'w') as out:
            out.write(','.join(matches))
    except Exception as e:
        raise f'Error occured: {e}'
    
if __name__ == "__main__":
    try:
        extract_gene_name()
    except Exception as e:
        print(f'An error occured: {e}')