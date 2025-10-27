#reverse_complement.py

#Prompt the user to provide their input DNA sequence
dna_seq = input("Please provide your DNA sequence:")

def reverse_complement(dna_seq):
    """Generates the reverse complement of an input DNA sequence"""
    complement_ref = dna_seq.maketrans('agctAGCT', 'tcgaTCGA') #Create a translation reference
    dna_complement = dna_seq.translate(complement_ref) #Gives the complementary sequence
    return dna_complement[::-1] #Reverses the complementary sequence
print(reverse_complement(dna_seq)) 
