#nucleotide_counter.py

#Let's count the nucleotides in a given DNA sequence!

#Import the Counter method from the collections library
from collections import Counter

#Prompt user for their DNA sequence

dna_seq = input("Please provide your DNA sequence:")

#Use Counter to compute the counts of each nucleotide
nucleotide_counter = Counter(dna_seq)

#Print nucleotide counts
print(nucleotide_counter)


