# Reverse Complement
sequence = input("Please, provide your sequence to get it's complemently strand ")
print(f"Here is your sequence: {sequence.upper()}")
seq_reversed = []
def reverse_complement(sequence):
    sequence = sequence.upper()
    reversed_seq = sequence[::-1]
    seq_reversed = []

    for i in reversed_seq:
        if i == "A":
            seq_reversed.append("T")
        elif i == "T":
            seq_reversed.append("A")
        elif i == "C":
            seq_reversed.append("G")
        elif i == "G":
            seq_reversed.append("C")
        else:
            seq_reversed.append("N")  

    # Join list into a string
    return ''.join(seq_reversed)
        
        
comple_reversed_seq = reverse_complement(sequence)
print(f"Here is your reverse strand {comple_reversed_seq}")
