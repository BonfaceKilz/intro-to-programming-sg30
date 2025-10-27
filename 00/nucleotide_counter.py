#!/bin/usr/python3

dna = input ("Enter your DNA Sequence : ").upper()

a = dna.count("A")
t = dna.count("T")
g = dna.count("G")
c = dna.count("C")

print(f"A = {a}, T = {t}, G = {g}, C = {c}")


