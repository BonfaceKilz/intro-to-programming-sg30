#!/usr/bin/env python3

# Importing data 

with open("extract_genome.txt", "r") as file:
    for line in file:
        parts = line.strip().split()
        gene_part = parts[0]
        gene_name = gene_part.split(":")[1]
        
        print(gene_name)


