def count_nucleotides(dna_sequence):
    # Convert to uppercase to ensure case-insensitivity
    dna_sequence = dna_sequence.upper()
    
    counts = {
        'A': dna_sequence.count('A'),
        'T': dna_sequence.count('T'),
        'G': dna_sequence.count('G'),
        'C': dna_sequence.count('C')
    }
    return counts

# Example usage
if __name__ == "__main__":
    sample_dna = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"
    result = count_nucleotides(sample_dna)
    
    print("DNA Sequence:", sample_dna)
    print("Nucleotide Counts:")
    for base, count in result.items():
        print(f"{base}: {count}")
