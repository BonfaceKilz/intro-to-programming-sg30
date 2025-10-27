#extract_genome.py

import re
import csv

#Regex pattern
pattern = r"[A-Z0-9-]+"

#Read from the file containing the gene names
with open("homo_sapiens.txt", "r") as _f:
  gene_names = _f.read()
  print(gene_names)

#Create an empty list for storing the extracted gene names
genes = []

#Iterate through the headers in the input file and search for the matches
for gene_header in gene_names:
    match = re.search(pattern, gene_header)
    if match:
        print("Gene names:", match.group())
        genes.append(match.group())
    else:
        print("No match")
print(genes)

#Remove the unwanted matches and concatenate the gene names accordingly
human_genes = []
temp = ""

for character in genes:
    if character == "H":
        if temp:
           human_genes.append(temp)
           temp = ""
    else:
        temp += character

if temp:
    human_genes.append(temp)
print(human_genes)

#Write the gene names to an output csv files
with open("gene_names.csv", "w", newline = "") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(["gene_name"])
    for gene in human_genes:
        writer.writerow([gene])


