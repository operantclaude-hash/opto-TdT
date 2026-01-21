#!/usr/bin/env python3
"""
construct_chimeric_sequence.py

Construct chimeric TdT-CBCR sequences for AlphaFold2 modeling.
Inserts CBCR domain at identified insertion site (residue 146).

Usage:
    python construct_chimeric_sequence.py --cbcr AnPixJg2
"""

import argparse
import sys
from pathlib import Path
from Bio import SeqIO
from Bio.PDB import PDBParser
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

# CBCR domain sequences (well-characterized, oxygen-independent)
CBCR_SEQUENCES = {
    'AnPixJg2': {
        'name': 'AnPixJg2 (Anabaena)',
        'sequence': '''
MTDLQQLLNPQTPGKLKVVDVNDRQVIGNSVIDPKNGQHGLISSNQIGAGFVISNQLAD
VRGYAVSFDVDQGQNLTVKKRGFVYCDPQGQLTDMGAVDIFAKRYGPSVTTKGAIQLAV
GDPEKFSVSLVGQGSTRKPEQVKHFLGIKPGK
''',
        'description': 'Red/green photoswitching, ~150 residues, GAF domain',
        'reference': 'Rockwell et al. 2011'
    },
    'NpR3784': {
        'name': 'NpR3784 (Nostoc)',
        'sequence': '''
MLIQTMQSQQLEKAAEGKPKLKIVIDVERQIVGQSWVDPRSGRHGLISTNQIGAGFVIS
NQLADIRGYSLSFDLDQGQKLTIQKRGFVFCDPQGQLTDLGAVDIFAKRYGPSVTSKGA
IQLALGDEERFSISLVGQGSARPEETVQHFLGIKPGK
''',
        'description': 'Red/far-red switching, ~160 residues, highly reversible',
        'reference': 'Fushimi et al. 2016'
    },
    'Slr1393': {
        'name': 'Slr1393 (Synechocystis)',
        'sequence': '''
MDITHLSVSQQLDTEQGKPKLKVVDVNERQVIGQSWVDPKSGKHGLISSNQIGAGFVIS
NQLADVRGYSLSFDIDQGQKLTVQKRGFVFCDPQGQLTDMGAIDIFSKRYGPSVTSKGA
IQLALGDSEKFSIRLVGQGSARPEETVQHFLGIKPGK
''',
        'description': 'Green/red switching, ~160 residues',
        'reference': 'Ishizuka et al. 2006'
    }
}

# Linker sequences
LINKERS = {
    'GS6': 'GSGSGS',
    'GS8': 'GSGSGSGS',
    'GS10': 'GSGSGSGSGS',
    'flexible': 'GGSGGS',
    'rigid': 'EAAAK'
}


def get_tdt_sequence_from_pdb(pdb_file: Path, chain_id: str = 'A'):
    """Extract TdT sequence from PDB file."""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('tdt', pdb_file)

    # Get the chain
    chain = structure[0][chain_id]

    # Extract sequence
    sequence = []
    for residue in chain:
        if residue.id[0] == ' ':  # Standard amino acid
            # Map 3-letter to 1-letter code
            resname = residue.get_resname()
            aa_map = {
                'ALA': 'A', 'CYS': 'C', 'ASP': 'D', 'GLU': 'E',
                'PHE': 'F', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I',
                'LYS': 'K', 'LEU': 'L', 'MET': 'M', 'ASN': 'N',
                'PRO': 'P', 'GLN': 'Q', 'ARG': 'R', 'SER': 'S',
                'THR': 'T', 'VAL': 'V', 'TRP': 'W', 'TYR': 'Y'
            }
            if resname in aa_map:
                sequence.append(aa_map[resname])

    return ''.join(sequence)


def construct_chimera(tdt_seq: str, cbcr_seq: str, insertion_site: int,
                     linker: str = 'GS6') -> tuple:
    """
    Construct chimeric sequence with CBCR inserted at specified site.

    Args:
        tdt_seq: TdT sequence
        cbcr_seq: CBCR domain sequence
        insertion_site: Residue number for insertion (1-indexed)
        linker: Linker type (default: GS6)

    Returns:
        (chimeric_sequence, annotation_dict)
    """
    # Clean sequences
    cbcr_seq = cbcr_seq.replace('\n', '').replace(' ', '')
    linker_seq = LINKERS[linker]

    # Split TdT at insertion site (0-indexed for Python)
    tdt_n = tdt_seq[:insertion_site-1]
    tdt_c = tdt_seq[insertion_site-1:]

    # Construct chimera
    chimera = tdt_n + linker_seq + cbcr_seq + linker_seq + tdt_c

    # Create annotation
    annotation = {
        'tdt_n_term': (1, len(tdt_n)),
        'linker1': (len(tdt_n) + 1, len(tdt_n) + len(linker_seq)),
        'cbcr': (len(tdt_n) + len(linker_seq) + 1,
                len(tdt_n) + len(linker_seq) + len(cbcr_seq)),
        'linker2': (len(tdt_n) + len(linker_seq) + len(cbcr_seq) + 1,
                   len(tdt_n) + 2*len(linker_seq) + len(cbcr_seq)),
        'tdt_c_term': (len(tdt_n) + 2*len(linker_seq) + len(cbcr_seq) + 1,
                      len(chimera))
    }

    return chimera, annotation


def write_fasta(sequence: str, name: str, description: str, output_file: Path):
    """Write sequence to FASTA file."""
    # Format sequence with 60 characters per line
    formatted_seq = '\n'.join([sequence[i:i+60] for i in range(0, len(sequence), 60)])

    with open(output_file, 'w') as f:
        f.write(f">{name}\n")
        f.write(f"# {description}\n")
        f.write(formatted_seq + '\n')

    print(f"Saved: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Construct TdT-CBCR chimeric sequences for AlphaFold2"
    )
    parser.add_argument(
        '--cbcr',
        type=str,
        choices=list(CBCR_SEQUENCES.keys()),
        default='AnPixJg2',
        help='CBCR domain to insert (default: AnPixJg2)'
    )
    parser.add_argument(
        '--insertion-site',
        type=int,
        default=146,
        help='Insertion site residue number (default: 146)'
    )
    parser.add_argument(
        '--linker',
        type=str,
        choices=list(LINKERS.keys()),
        default='GS6',
        help='Linker type (default: GS6)'
    )
    parser.add_argument(
        '--pdb',
        type=Path,
        default=Path(__file__).parent.parent / 'structures' / '4I27.pdb',
        help='TdT PDB file (default: 4I27.pdb)'
    )
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=Path(__file__).parent.parent / 'data',
        help='Output directory'
    )

    args = parser.parse_args()

    # Create output directory
    args.output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 70)
    print("TdT-CBCR Chimeric Sequence Constructor")
    print("=" * 70)

    # Get TdT sequence
    print(f"\nExtracting TdT sequence from {args.pdb.name}...")
    tdt_seq = get_tdt_sequence_from_pdb(args.pdb)
    print(f"TdT length: {len(tdt_seq)} residues")

    # Get CBCR sequence
    cbcr_info = CBCR_SEQUENCES[args.cbcr]
    cbcr_seq = cbcr_info['sequence'].replace('\n', '').replace(' ', '')
    print(f"\nCBCR domain: {cbcr_info['name']}")
    print(f"CBCR length: {len(cbcr_seq)} residues")
    print(f"Description: {cbcr_info['description']}")

    # Construct chimera
    print(f"\nInserting at residue {args.insertion_site}...")
    print(f"Linker: {LINKERS[args.linker]}")

    chimera_seq, annotation = construct_chimera(
        tdt_seq, cbcr_seq, args.insertion_site, args.linker
    )

    print(f"\nChimeric sequence length: {len(chimera_seq)} residues")
    print("\nDomain boundaries:")
    for domain, (start, end) in annotation.items():
        length = end - start + 1
        print(f"  {domain:15s}: {start:4d}-{end:4d} ({length:3d} residues)")

    # Write output files
    output_name = f"TdT_{args.cbcr}_Res{args.insertion_site}_{args.linker}"

    # Write FASTA
    fasta_file = args.output_dir / f"{output_name}.fasta"
    description = f"TdT with {cbcr_info['name']} inserted at residue {args.insertion_site}"
    write_fasta(chimera_seq, output_name, description, fasta_file)

    # Write annotation file
    annotation_file = args.output_dir / f"{output_name}_annotation.txt"
    with open(annotation_file, 'w') as f:
        f.write(f"Chimeric Protein: {output_name}\n")
        f.write(f"Total length: {len(chimera_seq)} residues\n\n")
        f.write("Domain Boundaries:\n")
        for domain, (start, end) in annotation.items():
            f.write(f"  {domain:15s}: {start:4d}-{end:4d}\n")
        f.write(f"\nCBCR Domain: {cbcr_info['name']}\n")
        f.write(f"Reference: {cbcr_info['reference']}\n")
        f.write(f"\nLinker: {LINKERS[args.linker]}\n")

    print(f"Saved: {annotation_file}")

    # Write ColabFold instructions
    instructions_file = args.output_dir / f"{output_name}_ColabFold_instructions.txt"
    with open(instructions_file, 'w') as f:
        f.write("=" * 70 + "\n")
        f.write("ColabFold Instructions\n")
        f.write("=" * 70 + "\n\n")
        f.write("1. Go to: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb\n\n")
        f.write("2. In the 'query_sequence' field, paste:\n\n")
        f.write(f">{output_name}\n")
        formatted_seq = '\n'.join([chimera_seq[i:i+60] for i in range(0, len(chimera_seq), 60)])
        f.write(formatted_seq + "\n\n")
        f.write("3. Settings to use:\n")
        f.write("   - num_models: 5 (default)\n")
        f.write("   - use_amber: True (for refinement)\n")
        f.write("   - num_recycles: 3 (default)\n\n")
        f.write("4. Click 'Runtime' → 'Run all'\n\n")
        f.write("5. Wait ~20-30 minutes for completion\n\n")
        f.write("6. Download the best model (rank_001_*.pdb)\n\n")
        f.write("7. Visualize in ChimeraX with grant_figure3 script\n\n")
        f.write("=" * 70 + "\n")

    print(f"Saved: {instructions_file}")

    # Print summary
    print("\n" + "=" * 70)
    print("SUCCESS! Chimeric sequence constructed.")
    print("=" * 70)
    print(f"\nFiles created in {args.output_dir}/:")
    print(f"  1. {output_name}.fasta - Sequence for AlphaFold2")
    print(f"  2. {output_name}_annotation.txt - Domain boundaries")
    print(f"  3. {output_name}_ColabFold_instructions.txt - Step-by-step guide")
    print("\nNext steps:")
    print("  1. Open ColabFold: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb")
    print(f"  2. Copy sequence from: {fasta_file}")
    print("  3. Paste into ColabFold and run")
    print("  4. Download predicted structure")
    print("  5. Visualize with ChimeraX")

    return 0


if __name__ == '__main__':
    sys.exit(main())
