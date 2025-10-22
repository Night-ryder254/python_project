import re

# Step 1: Read the raw sequence file
with open("preproinsulin-seq.txt", "r") as f:
    data = f.read()

# Step 2: Remove the 'ORIGIN' line, slashes, digits, and whitespace
# Explanation:
#   - (?i) makes regex case-insensitive
#   - remove ORIGIN and // markers
#   - remove numbers, spaces, and line breaks
cleaned = re.sub(r'(?i)origin|\s|/|\d', '', data)

# Step 3: Ensure only lowercase amino acid letters remain
cleaned = cleaned.lower()

# Step 4: Write to the cleaned file
with open("preproinsulin-seq-clean.txt", "w") as f:
    f.write(cleaned)

# Step 5: Print confirmation
print("Cleaned sequence length:", len(cleaned))
print("Cleaned sequence:")
print(cleaned)

# Step 4: Split into parts according to amino acid positions
segments = {
    "lsinsulin-seq-clean.txt": cleaned[0:24],   # signal peptide
    "binsulin-seq-clean.txt": cleaned[24:54],   # B chain
    "cinsulin-seq-clean.txt": cleaned[54:89],   # C peptide
    "ainsulin-seq-clean.txt": cleaned[89:110],  # A chain
}

# Step 5: Save each segment and print details
for filename, segment in segments.items():
    with open(filename, "w") as f:
        f.write(segment)
    print(f" {filename}: {len(segment)} characters")

print("\n All sequences successfully cleaned and split!")

