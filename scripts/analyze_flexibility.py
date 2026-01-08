#!/usr/bin/env python3
"""
analyze_flexibility.py

Analyze TdT structure to identify permissive insertion sites based on:
- B-factor analysis (flexibility)
- Secondary structure
- Solvent accessibility
- Distance from active site
- Loop regions

Usage:
    python analyze_flexibility.py --pdb ../structures/4I27.pdb
    python analyze_flexibility.py --pdb ../structures/4I27.pdb --chain A --output-dir ../outputs/analysis
"""

import os
import sys
import argparse
import warnings
from pathlib import Path
from typing import Dict, List, Tuple
import numpy as np
import pandas as pd
from Bio.PDB import PDBParser, DSSP, Selection, NeighborSearch
from Bio.PDB.Polypeptide import PPBuilder
import matplotlib.pyplot as plt
import seaborn as sns

# Suppress BioPython warnings
warnings.filterwarnings('ignore')

# Key TdT active site residues (bovine numbering)
ACTIVE_SITE_RESIDUES = {
    'catalytic': [343, 345, 457],  # D343, D345, E457
    'metal_binding': [343, 345, 434],  # D343, D345, D434
}

# Secondary structure codes
SS_CODES = {
    'H': 'helix',
    'B': 'beta_bridge',
    'E': 'beta_strand',
    'G': '3-10_helix',
    'I': 'pi_helix',
    'T': 'turn',
    'S': 'bend',
    '-': 'loop',
    'C': 'coil'
}


def load_structure(pdb_file: Path, chain_id: str = None):
    """Load PDB structure and optionally select a chain."""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', pdb_file)
    model = structure[0]  # Use first model

    if chain_id:
        if chain_id not in [c.id for c in model]:
            raise ValueError(f"Chain {chain_id} not found. Available chains: {[c.id for c in model]}")
        return structure, model[chain_id]
    else:
        # Return first chain by default
        chain = list(model)[0]
        print(f"No chain specified, using chain {chain.id}")
        return structure, chain


def analyze_bfactors(chain) -> pd.DataFrame:
    """
    Analyze B-factors (temperature factors) for each residue.
    Higher B-factors indicate more flexibility.
    """
    data = []

    for residue in chain:
        if residue.id[0] == ' ':  # Standard amino acid
            res_name = residue.get_resname()
            res_num = residue.id[1]

            # Calculate average B-factor for residue
            bfactors = [atom.get_bfactor() for atom in residue if atom.element != 'H']

            if bfactors:
                avg_bfactor = np.mean(bfactors)
                max_bfactor = np.max(bfactors)

                data.append({
                    'residue_number': res_num,
                    'residue_name': res_name,
                    'avg_bfactor': avg_bfactor,
                    'max_bfactor': max_bfactor,
                    'num_atoms': len(bfactors)
                })

    df = pd.DataFrame(data)

    # Calculate percentiles for flexibility scoring
    if not df.empty:
        df['bfactor_percentile'] = df['avg_bfactor'].rank(pct=True) * 100

    return df


def analyze_secondary_structure(pdb_file: Path, chain_id: str) -> pd.DataFrame:
    """
    Analyze secondary structure using DSSP.
    Loops are generally more permissive for insertions.
    """
    try:
        parser = PDBParser(QUIET=True)
        structure = parser.get_structure('protein', pdb_file)
        model = structure[0]

        # Run DSSP (requires DSSP to be installed)
        dssp = DSSP(model, str(pdb_file), dssp='dssp')

        data = []
        for key in dssp:
            chain, res_id = key
            if chain == chain_id:
                ss_code = dssp[key][2]
                ss_type = SS_CODES.get(ss_code, 'unknown')
                acc = dssp[key][3]  # Solvent accessibility

                data.append({
                    'residue_number': res_id[1],
                    'ss_code': ss_code,
                    'ss_type': ss_type,
                    'accessibility': acc
                })

        return pd.DataFrame(data)

    except Exception as e:
        print(f"Warning: DSSP analysis failed: {e}")
        print("DSSP must be installed separately. Skipping secondary structure analysis.")
        return pd.DataFrame()


def calculate_distance_from_active_site(chain, active_site_residues: List[int]) -> pd.DataFrame:
    """
    Calculate minimum distance from each residue to the active site.
    """
    data = []

    # Get CA atoms of active site residues
    active_site_atoms = []
    for residue in chain:
        if residue.id[1] in active_site_residues:
            if 'CA' in residue:
                active_site_atoms.append(residue['CA'])

    if not active_site_atoms:
        print(f"Warning: Active site residues {active_site_residues} not found")
        return pd.DataFrame()

    # Calculate distance for each residue
    for residue in chain:
        if residue.id[0] == ' ' and 'CA' in residue:
            res_num = residue.id[1]
            ca_atom = residue['CA']

            # Find minimum distance to active site
            min_dist = min([ca_atom - as_atom for as_atom in active_site_atoms])

            data.append({
                'residue_number': res_num,
                'distance_to_active_site': min_dist
            })

    return pd.DataFrame(data)


def identify_loops(df: pd.DataFrame, window_size: int = 5) -> pd.DataFrame:
    """
    Identify loop regions based on secondary structure.
    """
    if 'ss_type' not in df.columns:
        return df

    # Mark loop regions
    df['is_loop'] = df['ss_type'].isin(['loop', 'coil', 'turn', 'bend'])

    # Identify continuous loop regions
    loop_regions = []
    in_loop = False
    loop_start = None

    for idx, row in df.iterrows():
        if row['is_loop'] and not in_loop:
            loop_start = row['residue_number']
            in_loop = True
        elif not row['is_loop'] and in_loop:
            loop_end = df.iloc[idx - 1]['residue_number']
            if loop_end - loop_start >= window_size - 1:
                loop_regions.append((loop_start, loop_end))
            in_loop = False

    # Handle case where loop extends to end
    if in_loop:
        loop_end = df.iloc[-1]['residue_number']
        if loop_end - loop_start >= window_size - 1:
            loop_regions.append((loop_start, loop_end))

    return df, loop_regions


def rank_insertion_sites(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rank potential insertion sites based on multiple criteria.

    Scoring criteria:
    - High B-factor (flexible) = good
    - Loop region = good
    - Far from active site = good
    - High solvent accessibility = good
    """
    if df.empty:
        return df

    # Normalize scores to 0-1 range
    df['flexibility_score'] = df['avg_bfactor'] / df['avg_bfactor'].max() if 'avg_bfactor' in df.columns else 0
    df['distance_score'] = df['distance_to_active_site'] / df['distance_to_active_site'].max() if 'distance_to_active_site' in df.columns else 0
    df['loop_score'] = df['is_loop'].astype(float) if 'is_loop' in df.columns else 0
    df['accessibility_score'] = df['accessibility'] / 100.0 if 'accessibility' in df.columns else 0

    # Combined score (weights can be adjusted)
    weights = {
        'flexibility': 0.25,
        'distance': 0.35,
        'loop': 0.25,
        'accessibility': 0.15
    }

    df['insertion_score'] = (
        weights['flexibility'] * df['flexibility_score'] +
        weights['distance'] * df['distance_score'] +
        weights['loop'] * df['loop_score'] +
        weights['accessibility'] * df['accessibility_score']
    )

    # Sort by score
    df = df.sort_values('insertion_score', ascending=False)

    return df


def plot_analysis(df: pd.DataFrame, output_dir: Path, pdb_id: str):
    """Generate visualization plots."""
    output_dir.mkdir(parents=True, exist_ok=True)

    # Set style
    sns.set_style('whitegrid')

    # Plot 1: B-factor profile
    if 'avg_bfactor' in df.columns:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.plot(df['residue_number'], df['avg_bfactor'], linewidth=1.5)
        ax.set_xlabel('Residue Number')
        ax.set_ylabel('Average B-factor')
        ax.set_title(f'{pdb_id} - B-factor Profile')
        plt.tight_layout()
        plt.savefig(output_dir / f'{pdb_id}_bfactor_profile.png', dpi=300)
        plt.close()

    # Plot 2: Distance from active site
    if 'distance_to_active_site' in df.columns:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.plot(df['residue_number'], df['distance_to_active_site'], linewidth=1.5, color='coral')
        ax.set_xlabel('Residue Number')
        ax.set_ylabel('Distance to Active Site (Å)')
        ax.set_title(f'{pdb_id} - Distance from Active Site')
        plt.tight_layout()
        plt.savefig(output_dir / f'{pdb_id}_active_site_distance.png', dpi=300)
        plt.close()

    # Plot 3: Combined insertion score
    if 'insertion_score' in df.columns:
        fig, ax = plt.subplots(figsize=(12, 4))
        colors = df['is_loop'].map({True: 'green', False: 'gray'}) if 'is_loop' in df.columns else 'steelblue'
        ax.scatter(df['residue_number'], df['insertion_score'], c=colors, alpha=0.6, s=20)
        ax.set_xlabel('Residue Number')
        ax.set_ylabel('Insertion Site Score')
        ax.set_title(f'{pdb_id} - Candidate Insertion Sites (green = loops)')
        plt.tight_layout()
        plt.savefig(output_dir / f'{pdb_id}_insertion_scores.png', dpi=300)
        plt.close()

    print(f"\nPlots saved to {output_dir}/")


def main():
    parser = argparse.ArgumentParser(
        description="Analyze TdT flexibility and identify insertion sites"
    )
    parser.add_argument(
        '--pdb',
        type=Path,
        required=True,
        help='Path to PDB file'
    )
    parser.add_argument(
        '--chain',
        type=str,
        help='Chain ID to analyze (default: first chain)'
    )
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=Path(__file__).parent.parent / 'outputs' / 'analysis',
        help='Output directory for results'
    )
    parser.add_argument(
        '--plot',
        action='store_true',
        help='Generate plots'
    )

    args = parser.parse_args()

    if not args.pdb.exists():
        print(f"Error: PDB file not found: {args.pdb}")
        return 1

    pdb_id = args.pdb.stem
    print(f"Analyzing {pdb_id}...")
    print("=" * 60)

    # Load structure
    structure, chain = load_structure(args.pdb, args.chain)
    chain_id = chain.id
    print(f"Chain: {chain_id}")

    # Analyze B-factors
    print("\n1. Analyzing B-factors...")
    bfactor_df = analyze_bfactors(chain)

    # Analyze secondary structure
    print("2. Analyzing secondary structure...")
    ss_df = analyze_secondary_structure(args.pdb, chain_id)

    # Calculate distance from active site
    print("3. Calculating distance from active site...")
    distance_df = calculate_distance_from_active_site(chain, ACTIVE_SITE_RESIDUES['catalytic'])

    # Merge all analyses
    print("4. Combining analyses...")
    df = bfactor_df.copy()

    if not ss_df.empty:
        df = df.merge(ss_df, on='residue_number', how='left')
        df, loop_regions = identify_loops(df)
        print(f"\nIdentified {len(loop_regions)} loop regions:")
        for start, end in loop_regions:
            print(f"  Loop: {start}-{end} ({end - start + 1} residues)")

    if not distance_df.empty:
        df = df.merge(distance_df, on='residue_number', how='left')

    # Rank insertion sites
    print("\n5. Ranking insertion sites...")
    df = rank_insertion_sites(df)

    # Save results
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output_file = args.output_dir / f'{pdb_id}_insertion_sites.csv'
    df.to_csv(output_file, index=False)
    print(f"\nResults saved to: {output_file}")

    # Display top candidates
    print("\nTop 10 Candidate Insertion Sites:")
    print("=" * 60)
    top_sites = df.head(10)
    display_cols = ['residue_number', 'residue_name', 'insertion_score', 'avg_bfactor', 'distance_to_active_site']
    display_cols = [col for col in display_cols if col in df.columns]
    print(top_sites[display_cols].to_string(index=False))

    # Generate plots
    if args.plot:
        print("\n6. Generating plots...")
        plot_analysis(df, args.output_dir, pdb_id)

    return 0


if __name__ == '__main__':
    sys.exit(main())
