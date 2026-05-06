def gc_content(sequence):
    g = sequence.count('G')
    c = sequence.count('C')
    return (g + c) / len(sequence) * 100

def reverse_complement(sequence):
    complement = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}
    return ''.join(complement[base] for base in reversed(sequence))

def transcribe_dna(sequence):
    return sequence.replace('T', 'U')

dna = "ATGCGTACGTAGCTAGCTAG"

print("DNA:", dna)
print("GC Content:", gc_content(dna))
print("Reverse Complement:", reverse_complement(dna))
print("RNA:", transcribe_dna(dna))
