#Extract all the gene names given a file
import re

text1 = 'gene:BRCA1 organism:Homo sapiens'
text2 = 'gene:TP53 organism:Homo sapiens'
text3 = 'gene:MT-CO1 organism:Homo sapiens'
def gene_name(text):
    gene_1 = re.search(r"gene:([^\s]+)", text)
    print(gene_1)
    
gene= gene_name(text1)
print(gene)
