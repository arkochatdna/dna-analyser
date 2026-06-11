"""
╔══════════════════════════════════════════════════════════╗
║         DNA SEQUENCE ANALYSER  —  Project 1              ║
║  Pure Python · No external libraries · No pip installs   ║
╚══════════════════════════════════════════════════════════╝

HOW TO RUN:
  python3 dna_analyser.py                  ← interactive menu
  python3 dna_analyser.py myseq.fasta      ← pass a file directly
  python3 dna_analyser.py myseq.fasta BRCA1 ← file + gene name

FASTA files can be downloaded from:
  https://www.ncbi.nlm.nih.gov/  → search gene → FASTA button
"""

import sys
import os


# ══════════════════════════════════════════════════════════
# CONSTANTS  —  hardcoded biology lookups
# ══════════════════════════════════════════════════════════

# Full standard codon table: all 64 codons → amino acid (1-letter)
# Stop codons → '*'
CODON_TABLE = {
    'TTT': 'F', 'TTC': 'F', 'TTA': 'L', 'TTG': 'L',
    'CTT': 'L', 'CTC': 'L', 'CTA': 'L', 'CTG': 'L',
    'ATT': 'I', 'ATC': 'I', 'ATA': 'I', 'ATG': 'M',
    'GTT': 'V', 'GTC': 'V', 'GTA': 'V', 'GTG': 'V',
    'TCT': 'S', 'TCC': 'S', 'TCA': 'S', 'TCG': 'S',
    'CCT': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
    'ACT': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
    'GCT': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
    'TAT': 'Y', 'TAC': 'Y', 'TAA': '*', 'TAG': '*',
    'CAT': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
    'AAT': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
    'GAT': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
    'TGT': 'C', 'TGC': 'C', 'TGA': '*', 'TGG': 'W',
    'CGT': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
    'AGT': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',
    'GGT': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',
}

# Base-complement pairs for reverse complement calculation
COMPLEMENT = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G', 'N': 'N'}


# ══════════════════════════════════════════════════════════
# INPUT HANDLING  —  three ways to get a sequence
# ══════════════════════════════════════════════════════════

def load_fasta_file(filepath):
    """
    Read a .fasta or .fa file from disk.
    FASTA format: first line starts with '>' (header), rest is sequence.
    We skip all header lines and concatenate sequence lines.
    """
    if not os.path.exists(filepath):
        print(f"\n  ✗ File not found: {filepath}")
        print("  Make sure the path is correct and the file exists.\n")
        sys.exit(1)

    sequence = ""
    gene_name = "Unknown"

    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('>'):
                # Header line — extract gene name from it
                # e.g. ">NM_007294.4 Homo sapiens BRCA1..."
                gene_name = line[1:60]  # first 60 chars after '>'
            else:
                sequence += line        # append sequence lines

    if not sequence:
        print(f"\n  ✗ No sequence found in file: {filepath}")
        sys.exit(1)

    return sequence, gene_name


def paste_sequence_interactively():
    """
    Let user paste a raw sequence OR a full FASTA block directly
    into the terminal. They press Enter twice (blank line) to finish.
    Handles both raw sequence and multi-line FASTA with > header.
    """
    print("\n  Paste your sequence below.")
    print("  Accepted formats:")
    print("    • Raw sequence:  ATGCGATCGATCG...")
    print("    • FASTA block:   >GeneName\\n ATGCGATCG...")
    print("  Press ENTER twice when done.\n")

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line == "" and lines:
            break
        lines.append(line)

    gene_name = "Pasted sequence"
    sequence = ""

    for line in lines:
        line = line.strip()
        if line.startswith('>'):
            gene_name = line[1:60]  # grab name from FASTA header
        else:
            sequence += line

    if not sequence:
        print("\n  ✗ No sequence detected. Exiting.")
        sys.exit(1)

    return sequence, gene_name


def get_input():
    """
    Master input router — decides which input method to use:
      1. Command-line argument  →  python3 dna_analyser.py myfile.fasta
      2. Interactive menu       →  python3 dna_analyser.py  (no args)
    """

    # ── Option A: file path passed as command-line argument
    if len(sys.argv) >= 2:
        filepath = sys.argv[1]
        gene_override = sys.argv[2] if len(sys.argv) >= 3 else None
        sequence, gene_name = load_fasta_file(filepath)
        if gene_override:
            gene_name = gene_override
        return sequence, gene_name

    # ── Option B: interactive menu
    print("\n" + "═" * 58)
    print("  DNA SEQUENCE ANALYSER  —  Choose input method")
    print("═" * 58)
    print("  [1]  Load a FASTA file from your computer")
    print("  [2]  Paste a sequence or FASTA block directly")
    print("  [3]  Use the built-in BRCA1 demo sequence")
    print("─" * 58)

    while True:
        choice = input("  Enter 1, 2, or 3: ").strip()
        if choice in ('1', '2', '3'):
            break
        print("  Please enter 1, 2, or 3.")

    if choice == '1':
        filepath = input("\n  Enter the full file path to your FASTA file:\n  > ").strip()
        # Strip surrounding quotes in case user copied path with quotes
        filepath = filepath.strip('"').strip("'")
        gene_override = input("  Gene name (press Enter to auto-detect): ").strip()
        sequence, gene_name = load_fasta_file(filepath)
        if gene_override:
            gene_name = gene_override
        return sequence, gene_name

    elif choice == '2':
        return paste_sequence_interactively()

    else:  # choice == '3'
        demo_seq = (
            "ATGGATTTATCTGCTCTTCGCGTTGAAGAAGTACAAAATGTCATTAATGCTATGCAGAAAAT"
            "CTTAGAGTGTCCCATCTGTCTGGAGTTGATCAAGGAACCTGTCTCCACAAAGTGTGACCACA"
            "TATTTTGCAAATTTTGCATGCTGAAACTTCTCAACCAGAAGAAAGGGCCTTCACAGTGTCCT"
            "TTATGTAAGAATGATATAACCAAAAGTAGCATAAGAAAATAAAGCCCAGTAGTAATAGTTTTT"
            "GGAATTTGAAGTAAAATACTGAATTTGTGTATAAAGAAGAATCTTTTATAATCATGGGAAAA"
            "TGGCCCAAATCTGTGACTTTTGGCATCGATGATTCAACATATCCTAAAGGCATGGAATGTTT"
            "TCCATGGCCCTTAAAACAGAGATTCATGTTGTCAGCAATACCTGATTTAATAAAAGGGATTTT"
            "TGGTACTTCAGGGTTTTTGCTGAAAAGATAATTTTTCCAAATGAAAAAG"
        )
        return demo_seq, "BRCA1 demo (NM_007294, first ~500 bp)"


# ══════════════════════════════════════════════════════════
# SEQUENCE PROCESSING FUNCTIONS
# ══════════════════════════════════════════════════════════

def clean_sequence(seq):
    """
    Sanitise the sequence before any analysis.
    - .upper()         : normalise case  (atg → ATG)
    - .replace(...)    : strip spaces, newlines, tabs
    - filter(...)      : keep only valid DNA bases, discard anything else
                         (e.g. numbers, dashes from alignment files)
    """
    seq = seq.upper().replace(" ", "").replace("\n", "").replace("\t", "").replace("\r", "")
    valid_bases = set("ACGTN")
    cleaned = ''.join(b for b in seq if b in valid_bases)
    discarded = len(seq) - len(cleaned)
    if discarded > 0:
        print(f"  ⚠  Note: {discarded} non-DNA characters removed from sequence.")
    return cleaned


def nucleotide_frequency(seq):
    """
    Count occurrences of each base using str.count().
    Returns a dict: {'A': n, 'C': n, 'G': n, 'T': n, 'N': n}
    Dict comprehension iterates over the string "ACGT" as if it were a list.
    """
    counts = {base: seq.count(base) for base in "ACGT"}
    counts['N'] = seq.count('N')
    return counts


def gc_content(seq):
    """
    GC% = (G + C) / total_length * 100
    Guard clause (if len > 0) prevents ZeroDivisionError on empty input.
    Biological relevance: GC-rich = thermally stable. Typical human gene ~50%.
    BRCA1 CDS is AT-rich at ~35% GC.
    """
    counts = nucleotide_frequency(seq)
    gc = counts['G'] + counts['C']
    return (gc / len(seq)) * 100 if len(seq) > 0 else 0


def reverse_complement(seq):
    """
    Two operations in one:
    1. reversed(seq)       : reads string right-to-left (3'→5' → 5'→3')
    2. COMPLEMENT.get(b,N) : swaps each base to its complement
    ''.join(...)           : stitches characters back into a string.
    Result = the antiparallel complementary strand, written 5'→3'.
    """
    return ''.join(COMPLEMENT.get(b, 'N') for b in reversed(seq))


def find_start_codons(seq):
    """
    Find ALL positions of ATG in the sequence.
    Uses str.find(sub, start) which returns -1 when no more found.
    start advances by 1 (not 3) to catch overlapping ATGs.
    +1 converts Python 0-based index to biological 1-based position.
    """
    positions = []
    start = 0
    while True:
        pos = seq.find('ATG', start)
        if pos == -1:
            break
        positions.append(pos + 1)   # +1 = 1-based biological convention
        start = pos + 1
    return positions


def find_orfs(seq, min_length=30):
    """
    ORF = Open Reading Frame: ATG → stop codon in same reading frame.
    DNA has 3 possible reading frames on the forward strand:
      Frame 1: starts at index 0  → codons at 0,3,6,9...
      Frame 2: starts at index 1  → codons at 1,4,7,10...
      Frame 3: starts at index 2  → codons at 2,5,8,11...
    For each frame, walk codon-by-codon. When ATG found, walk forward
    in steps of 3 until a stop codon. Record ORF if long enough.
    min_length=30 filters out trivially short matches (< 10 amino acids).
    """
    orfs = []
    stop_codons = {'TAA', 'TAG', 'TGA'}

    for frame in range(3):          # 0, 1, 2 → reading frames +1, +2, +3
        i = frame                   # starting index for this frame
        while i < len(seq) - 2:
            codon = seq[i:i+3]      # slice 3 bases

            if codon == 'ATG':      # found a start codon
                # inner loop: walk from this ATG in steps of 3
                for j in range(i, len(seq) - 2, 3):
                    stop = seq[j:j+3]
                    if stop in stop_codons:
                        orf_seq = seq[i:j+3]   # full ORF including stop
                        if len(orf_seq) >= min_length:
                            orfs.append({
                                'start':    i + 1,               # 1-based
                                'end':      j + 3,
                                'length':   len(orf_seq),
                                'frame':    frame + 1,
                                'preview':  orf_seq[:12] + '...' + orf_seq[-3:],
                                'stop':     stop
                            })
                        break       # stop searching for stop codons
            i += 3                  # advance to next codon in this frame
    return orfs


def translate(seq):
    """
    Walk through sequence in steps of 3 (range step=3).
    For each triplet, look up amino acid in CODON_TABLE.
    '?' returned for unknown/incomplete codons (.get fallback).
    Stop when '*' (stop codon) is reached — real translation does the same.
    ''.join() assembles the amino acid list into a protein string.
    """
    protein = []
    for i in range(0, len(seq) - 2, 3):
        codon = seq[i:i+3]
        aa = CODON_TABLE.get(codon, '?')
        protein.append(aa)
        if aa == '*':
            break
    return ''.join(protein)


# ══════════════════════════════════════════════════════════
# OUTPUT FORMATTING
# ══════════════════════════════════════════════════════════

def ascii_bar(label, value, max_val, width=22):
    """
    Draw a terminal bar chart without matplotlib.
    filled = proportional number of filled blocks.
    '█' * n  repeats the block character n times.
    '░' fills the remainder so bars are always the same total width.
    :.1f formats float to 1 decimal place.
    """
    filled = int((value / max_val) * width) if max_val > 0 else 0
    bar = '█' * filled + '░' * (width - filled)
    pct = (value / max_val * 100) if max_val > 0 else 0
    return f"  {label}  [{bar}]  {value:>5}  ({pct:.1f}%)"


def wrap_sequence(seq, width=60):
    """Split a long sequence into lines of `width` characters for display."""
    return '\n  '.join(seq[i:i+width] for i in range(0, len(seq), width))


# ══════════════════════════════════════════════════════════
# MAIN ANALYSIS  —  calls all functions and prints report
# ══════════════════════════════════════════════════════════

def analyse(raw_sequence, gene_name="Unknown"):

    # ── 1. Sanitise input first, always
    seq = clean_sequence(raw_sequence)
    total = len(seq)

    if total == 0:
        print("\n  ✗ Empty sequence after cleaning. Nothing to analyse.")
        sys.exit(1)

    # ── 2. Run all analyses
    counts    = nucleotide_frequency(seq)
    gc        = gc_content(seq)
    at        = 100 - gc
    rc        = reverse_complement(seq)
    atg_pos   = find_start_codons(seq)
    orfs      = find_orfs(seq, min_length=30)

    # Translate from the first ATG found
    first_atg_idx = seq.find('ATG')
    if first_atg_idx != -1:
        protein = translate(seq[first_atg_idx:])
    else:
        protein = None

    # ── 3. Print the report
    W = 60  # report width
    sep  = "═" * W
    line = "─" * W

    print(f"\n{sep}")
    print(f"  DNA SEQUENCE ANALYSER")
    print(f"  Gene / Source : {gene_name[:55]}")
    print(sep)

    # — Summary block
    print(f"\n  Sequence length : {total:,} bp")
    print(f"  GC content      : {gc:.2f}%  {'(AT-rich)' if gc < 45 else '(GC-rich)' if gc > 55 else '(balanced)'}")
    print(f"  AT content      : {at:.2f}%")
    print(f"  ATG start codon : {'✓  Found' if atg_pos else '✗  Not found'}")
    print(f"  ORFs detected   : {len(orfs)}")

    # — Nucleotide frequencies
    print(f"\n{line}")
    print("  NUCLEOTIDE FREQUENCIES")
    print(line)
    for base in "ACGT":
        print(ascii_bar(base, counts[base], total))
    if counts['N']:
        print(f"  N (unknown bases): {counts['N']}")

    # — Start codon positions
    print(f"\n{line}")
    print("  ATG START CODON POSITIONS  (1-based)")
    print(line)
    if atg_pos:
        print(f"  Count : {len(atg_pos)}")
        # Show up to 15 positions, then summarise
        shown = atg_pos[:15]
        print(f"  Pos   : {', '.join(str(p) for p in shown)}", end="")
        print(f"  ... (+{len(atg_pos)-15} more)" if len(atg_pos) > 15 else "")
    else:
        print("  No ATG codons found.")

    # — ORF table
    print(f"\n{line}")
    print(f"  OPEN READING FRAMES  (minimum 30 nt / 10 amino acids)")
    print(line)
    if orfs:
        print(f"  {'Frame':>6}  {'Start':>6}  {'End':>6}  {'Length':>8}  {'AA':>4}  Preview")
        print(f"  {'─'*6}  {'─'*6}  {'─'*6}  {'─'*8}  {'─'*4}  {'─'*22}")
        for orf in orfs[:8]:
            aa_len = (orf['length'] - 3) // 3  # exclude stop codon
            print(f"  {'  +' + str(orf['frame']):>6}  "
                  f"{orf['start']:>6}  "
                  f"{orf['end']:>6}  "
                  f"{orf['length']:>6} nt  "
                  f"{aa_len:>4} aa  "
                  f"{orf['preview']}")
        if len(orfs) > 8:
            print(f"  ... and {len(orfs)-8} more ORFs (increase min_length to filter)")
    else:
        print("  No ORFs found. Sequence may be non-coding or too short.")

    # — Translation
    print(f"\n{line}")
    print("  TRANSLATION  (from first ATG onwards)")
    print(line)
    if protein:
        # Print protein in blocks of 60 amino acids with position markers
        for i in range(0, len(protein), 60):
            block = protein[i:i+60]
            print(f"  {i+1:>4}  {block}")
        print(f"\n  Length : {len(protein)} amino acids")
        if '*' in protein:
            stop_idx = protein.index('*')
            print(f"  Stop   : at position {stop_idx + 1} (codon: "
                  f"{seq[first_atg_idx + stop_idx*3 : first_atg_idx + stop_idx*3 + 3]})")
    else:
        print("  No ATG found — cannot translate.")

    # — Reverse complement
    print(f"\n{line}")
    print("  REVERSE COMPLEMENT  (first 60 nt shown)")
    print(line)
    print(f"  5' {seq[:60]}... 3'  (original)")
    print(f"  3' {rc[-60:]}... 5'  (rev comp)")

    # — Full sequence display (first 300 nt)
    if total <= 300:
        print(f"\n{line}")
        print(f"  FULL SEQUENCE  ({total} bp)")
        print(line)
        print(f"  {wrap_sequence(seq)}")

    print(f"\n{sep}")
    print("  ANALYSIS COMPLETE")
    print(sep + "\n")

    return {
        'length':        total,
        'gc_content':    round(gc, 2),
        'at_content':    round(at, 2),
        'nucleotides':   counts,
        'atg_count':     len(atg_pos),
        'atg_positions': atg_pos,
        'num_orfs':      len(orfs),
        'protein':       protein,
    }


# ══════════════════════════════════════════════════════════
# ENTRY POINT
# ══════════════════════════════════════════════════════════

if __name__ == "__main__":
    sequence, gene_name = get_input()
    result = analyse(sequence, gene_name)