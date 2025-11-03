#nucleotide counter
sequence = input('Please, provide your sequence for nucleotide counting')
print(f"Here is your sequence: {sequence}")


def sum_it(sequence):
    sequence = sequence.upper()
    sequence = list(sequence)
    A_count = sequence.count('A')
    G_count = sequence.count('G')
    C_count = sequence.count('C')
    T_count = sequence.count('T')
    U_count = sequence.count('U')

    unknown_count = len(sequence) - (A_count + G_count + C_count + T_count + U_count)

    print (f"A_count: {A_count}\n" 
           f"G_count: {G_count}\n" 
           f"C_count: {C_count}\n" 
           f"T_count: {T_count}\n" 
           f"U_count: {U_count}\n"
           f"uknown_count: {unknown_count}")

print('Here is your count:')
count = sum_it(sequence)
