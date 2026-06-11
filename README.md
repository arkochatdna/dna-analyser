DNA Sequence Analyser

A pure Python command-line tool that analyses any DNA sequence and reports key biological features: GC content, nucleotide composition, start codons, open reading frames (ORFs), translated protein, and the reverse complement strand.

The biology

VCF files, FASTA files, and raw sequences are the starting point of almost every genomics pipeline. Before any advanced analysis (variant calling, alignment, expression analysis), it's essential to understand the basic composition and structure of a sequence:


GC content affects DNA stability — G-C base pairs form 3 hydrogen bonds vs 2 for A-T, so GC-rich regions are more thermally stable. GC content also varies by organism and genomic region (coding vs non-coding).
Start codons (ATG) mark where a ribosome begins translating mRNA into protein. Every protein-coding sequence begins with one.
Open Reading Frames (ORFs) are stretches of DNA from a start codon to a stop codon, read in one of three possible reading frames. Finding ORFs is the first step in identifying potential genes in an unannotated sequence.
Translation converts the nucleotide sequence into the amino acid sequence it encodes, using the standard genetic code (64 codons → 20 amino acids + 3 stop signals).
Reverse complement matters because DNA is double-stranded and antiparallel — a gene can be encoded on either strand, so analysing both is standard practice.


Features


Accepts input three ways: load a .fasta file, paste a sequence/FASTA block directly, or run a built-in BRCA1 demo
Cleans and validates input (handles lowercase, whitespace, FASTA headers, non-DNA characters)
Calculates GC/AT content and full nucleotide frequency breakdown
Finds all ATG start codon positions
Detects all ORFs across all 3 reading frames (configurable minimum length)
Translates from the first ATG to the first stop codon
Computes the reverse complement strand
Zero external dependencies — runs with stock Python 3


Usage

bash# Interactive menu
python3 dna_analyser.py

# Load a FASTA file directly
python3 dna_analyser.py mygene.fasta

# Load a FASTA file with a custom gene name label
python3 dna_analyser.py mygene.fasta "BRCA1"

Example output

Running the analyser on a 1,000 bp test sequence:

══════════════════════════════════════════════════════════
  DNA SEQUENCE ANALYSER
  Gene / Source : Pasted sequence
══════════════════════════════════════════════════════════

  Sequence length : 1,000 bp
  GC content      : 50.10%  (balanced)
  AT content      : 49.90%
  ATG start codon : ✓  Found
  ORFs detected   : 11

──────────────────────────────────────────────────────────
  NUCLEOTIDE FREQUENCIES
──────────────────────────────────────────────────────────
  A  [█████░░░░░░░░░░░░░░░░░]    255  (25.5%)
  C  [█████░░░░░░░░░░░░░░░░░]    247  (24.7%)
  G  [█████░░░░░░░░░░░░░░░░░]    254  (25.4%)
  T  [█████░░░░░░░░░░░░░░░░░]    244  (24.4%)

──────────────────────────────────────────────────────────
  ATG START CODON POSITIONS  (1-based)
──────────────────────────────────────────────────────────
  Count : 17
  Pos   : 115, 161, 170, 213, 253, 324, 425, 513, 529, 542, 589, 662, 682, 685, 827  ... (+2 more)

──────────────────────────────────────────────────────────
  OPEN READING FRAMES  (minimum 30 nt / 10 amino acids)
──────────────────────────────────────────────────────────
   Frame   Start     End    Length    AA  Preview
  ──────  ──────  ──────  ────────  ────  ──────────────────────
      +1     115     186      72 nt    23 aa  ATGAGTGCAATT...TAA
      +1     253     336      84 nt    27 aa  ATGTTAAAGACC...TAG
      +1     589     657      69 nt    22 aa  ATGATAGCATTC...TAA
      +1     682     891     210 nt    69 aa  ATGATGCATTTG...TAG
      +1     685     891     207 nt    68 aa  ATGCATTTGAGG...TAG
      +2     161     259      99 nt    32 aa  ATGAATATAATG...TAA
      +2     170     259      90 nt    29 aa  ATGCACGCCCTG...TAA
      +2     425     553     129 nt    42 aa  ATGGGAGCATCG...TAG
  ... and 3 more ORFs

──────────────────────────────────────────────────────────
  TRANSLATION  (from first ATG onwards)
──────────────────────────────────────────────────────────
     1  MSAITESPPEKWPTSHEYNARPG*

  Length : 24 amino acids
  Stop   : at position 24 (codon: TAA)

──────────────────────────────────────────────────────────
  REVERSE COMPLEMENT  (first 60 nt shown)
──────────────────────────────────────────────────────────
  5' TTGTGCACTCCGAGGTGGATATAAGGAACAGTAACTCTGCTTGGGGTGGCTTTCTTCAGA... 3'  (original)
  3' TCTGAAGAAAGCCACCCCAAGCAGAGTTACTGTTCCTTATATCCACCTCGGAGTGCACAA... 5'  (rev comp)

══════════════════════════════════════════════════════════
  ANALYSIS COMPLETE
══════════════════════════════════════════════════════════

Data source

Real FASTA sequences for human genes can be downloaded from NCBI Gene — search for a gene (e.g. BRCA1, TP53), open the RefSeq record, and use the "FASTA" option.

Requirements


Python 3.8 or later
No external libraries


Possible extensions


Add support for multi-FASTA files (analyse multiple sequences in one run)
Export results to CSV/JSON for downstream analysis
Add codon usage frequency analysis and visualisation
Compare GC content / ORF counts across multiple genes