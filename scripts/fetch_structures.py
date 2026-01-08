#!/usr/bin/env python3
"""
fetch_structures.py

Download TdT PDB structures from RCSB PDB database and generate summary information.

Usage:
    python fetch_structures.py
    python fetch_structures.py --pdb-ids 4I27 1JMS --output-dir ../structures
"""

import os
import sys
import argparse
import requests
from pathlib import Path
from typing import List, Dict
import pandas as pd
from Bio.PDB import PDBParser, PDBIO
from Bio.PDB.PDBIO import Select


# Default TdT PDB structures to download
DEFAULT_TDT_STRUCTURES = {
    'bovine': ['4I27', '1JMS', '1KEJ', '4LLF'],
    'human': ['4QZ9'],
    'murine': []  # Add murine structures if needed
}

# PDB download URL template
PDB_DOWNLOAD_URL = "https://files.rcsb.org/download/{pdb_id}.pdb"


def download_pdb(pdb_id: str, output_dir: Path) -> bool:
    """
    Download a PDB file from RCSB PDB.

    Args:
        pdb_id: PDB identifier (e.g., '4I27')
        output_dir: Directory to save the PDB file

    Returns:
        True if successful, False otherwise
    """
    pdb_id = pdb_id.upper()
    url = PDB_DOWNLOAD_URL.format(pdb_id=pdb_id)
    output_file = output_dir / f"{pdb_id}.pdb"

    try:
        print(f"Downloading {pdb_id}...", end=" ")
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        with open(output_file, 'w') as f:
            f.write(response.text)

        print(f"✓ Saved to {output_file}")
        return True

    except requests.exceptions.RequestException as e:
        print(f"✗ Failed: {e}")
        return False


def parse_pdb_info(pdb_file: Path) -> Dict:
    """
    Extract key information from a PDB file.

    Args:
        pdb_file: Path to PDB file

    Returns:
        Dictionary with PDB information
    """
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', pdb_file)

    # Extract basic info
    info = {
        'pdb_id': pdb_file.stem,
        'num_models': len(structure),
        'chains': [],
        'num_residues': 0,
        'num_atoms': 0,
        'resolution': None,
        'ligands': [],
        'metals': []
    }

    # Get chains and count atoms/residues
    for model in structure:
        for chain in model:
            chain_id = chain.get_id()
            info['chains'].append(chain_id)
            info['num_residues'] += len(chain)
            info['num_atoms'] += len(list(chain.get_atoms()))

    # Parse header for resolution (from PDB file)
    try:
        with open(pdb_file, 'r') as f:
            for line in f:
                if line.startswith('REMARK   2 RESOLUTION'):
                    parts = line.split()
                    if len(parts) >= 4 and parts[3] != 'NOT':
                        info['resolution'] = float(parts[3])
                        break
                elif line.startswith('HETATM'):
                    # Simple ligand detection
                    res_name = line[17:20].strip()
                    if res_name not in ['HOH', 'WAT'] and res_name not in info['ligands']:
                        info['ligands'].append(res_name)
    except Exception as e:
        print(f"Warning: Could not parse header info: {e}")

    info['chains'] = list(set(info['chains']))  # Remove duplicates

    return info


def generate_summary_table(structures_dir: Path, output_file: Path = None) -> pd.DataFrame:
    """
    Generate a summary table of all downloaded PDB structures.

    Args:
        structures_dir: Directory containing PDB files
        output_file: Optional path to save CSV summary

    Returns:
        DataFrame with summary information
    """
    pdb_files = list(structures_dir.glob("*.pdb"))

    if not pdb_files:
        print("No PDB files found in structures directory.")
        return pd.DataFrame()

    print(f"\nAnalyzing {len(pdb_files)} PDB structures...")

    summaries = []
    for pdb_file in pdb_files:
        try:
            info = parse_pdb_info(pdb_file)
            summaries.append(info)
        except Exception as e:
            print(f"Error parsing {pdb_file}: {e}")

    df = pd.DataFrame(summaries)

    # Format chains as comma-separated string
    if 'chains' in df.columns:
        df['chains'] = df['chains'].apply(lambda x: ','.join(sorted(x)) if x else '')

    if 'ligands' in df.columns:
        df['ligands'] = df['ligands'].apply(lambda x: ','.join(x) if x else '')

    # Save to CSV if requested
    if output_file:
        df.to_csv(output_file, index=False)
        print(f"\nSummary table saved to: {output_file}")

    return df


def main():
    parser = argparse.ArgumentParser(
        description="Download TdT PDB structures from RCSB PDB"
    )
    parser.add_argument(
        '--pdb-ids',
        nargs='+',
        help='Specific PDB IDs to download (default: bovine and human TdT structures)'
    )
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=Path(__file__).parent.parent / 'structures',
        help='Output directory for PDB files (default: ../structures)'
    )
    parser.add_argument(
        '--summary',
        action='store_true',
        help='Generate summary table after download'
    )

    args = parser.parse_args()

    # Create output directory if it doesn't exist
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # Determine which PDB IDs to download
    if args.pdb_ids:
        pdb_ids = args.pdb_ids
    else:
        # Use default TdT structures
        pdb_ids = []
        for species, ids in DEFAULT_TDT_STRUCTURES.items():
            pdb_ids.extend(ids)

    print(f"Downloading {len(pdb_ids)} PDB structures to {args.output_dir}")
    print("=" * 60)

    # Download each structure
    success_count = 0
    for pdb_id in pdb_ids:
        if download_pdb(pdb_id, args.output_dir):
            success_count += 1

    print("=" * 60)
    print(f"Downloaded {success_count}/{len(pdb_ids)} structures successfully")

    # Generate summary table
    if args.summary or success_count > 0:
        summary_file = args.output_dir.parent / 'outputs' / 'analysis' / 'structure_summary.csv'
        summary_file.parent.mkdir(parents=True, exist_ok=True)

        df = generate_summary_table(args.output_dir, summary_file)

        if not df.empty:
            print("\nStructure Summary:")
            print(df.to_string(index=False))

    return 0


if __name__ == '__main__':
    sys.exit(main())
