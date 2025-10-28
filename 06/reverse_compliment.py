# Create a function that takes a DNA sequence and returns its reverse complement

def reverse_compliment():
    """
    Generate the reverse complement of a DNA sequence.
    
    Args:
        None
        
    Returns:
        str: The reverse complement of the input DNA sequence.
    """
    dna_sequence = input("Enter a DNA sequence(can be capital or small): ").upper()
    if not all(base in 'ATCG' for base in dna_sequence):
        raise ValueError("Invalid DNA sequence. Only A, T, C, and G are allowed.")
    
    complement = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    reverse_comp = ''.join(complement[base] for base in reversed(dna_sequence))
    
    print(
        f'The DNA sequence is: {dna_sequence}\nThe reverse complement is: {reverse_comp}'
    )
    return reverse_comp

if __name__ == "__main__":
    try:
        reverse_compliment()
    except Exception as e:
        print(f'Error: {e}')