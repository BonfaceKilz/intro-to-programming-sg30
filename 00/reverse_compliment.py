#!/usr/bin/env python3

dna = input ("Enter DNA Seq: ").upper()
reverse_complement = dna.replace("A","t").replace("T","a").replace("G","c").replace("C","g").upper()[::-1]

print(f"Seq_Reverse_Complement : {reverse_complement}")

