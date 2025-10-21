# Create a function that takes a DNA sequence and returns a count for each base

def count_bases():
    """
    Count the occurrences of each base in a DNA sequence.
    
    Args:
        None
        
    Returns:
        dict: A dictionary with bases as keys and their counts as values.
    """
    dna_sequence = input("Enter a DNA sequence(can be capital or small): ").upper()
    if not all(base in 'ATCG' for base in dna_sequence):
        raise ValueError("Invalid DNA sequence. Only A, T, C, and G are allowed.")
    
    base_counts = {'A': 0, 'T': 0, 'C': 0, 'G': 0}
    
    for base in dna_sequence:
        if base in base_counts:
            base_counts[base] += 1

    formatted_counts = ', '.join(f'{base}= {count}' for base, count in base_counts.items())
    # Print the base count = base_counts
    print(f'Base counts are: {formatted_counts}')

    return base_counts

if __name__ == "__main__":
    try:
        count_bases()
    except Exception as e:
        print(f'Error: {e}')