#!/usr/bin/env python3
"""
visualize_3d_basic.py

Simple 3D visualization using matplotlib (no PyMOL/ChimeraX required).
Creates basic publication-ready figures.

Usage:
    python visualize_3d_basic.py --pdb ../structures/4I27.pdb
"""

import argparse
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from Bio.PDB import PDBParser


def load_structure(pdb_file):
    """Load PDB structure and extract CA coordinates."""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', pdb_file)

    coords = []
    residues = []
    bfactors = []

    for model in structure:
        for chain in model:
            for residue in chain:
                if residue.id[0] == ' ' and 'CA' in residue:
                    ca = residue['CA']
                    coords.append(ca.get_coord())
                    residues.append(residue.id[1])
                    bfactors.append(ca.get_bfactor())

    return np.array(coords), np.array(residues), np.array(bfactors)


def plot_structure_3d(coords, residues, bfactors,
                      active_site=[343, 345, 457],
                      insertion_sites=None,
                      output_file=None):
    """Create 3D visualization of protein structure."""

    fig = plt.figure(figsize=(12, 10))
    ax = fig.add_subplot(111, projection='3d')

    # Plot backbone as line
    ax.plot(coords[:, 0], coords[:, 1], coords[:, 2],
            'lightgray', linewidth=1, alpha=0.5, label='Backbone')

    # Color by B-factor
    scatter = ax.scatter(coords[:, 0], coords[:, 1], coords[:, 2],
                        c=bfactors, cmap='coolwarm', s=20, alpha=0.6)

    # Highlight active site
    active_indices = [i for i, r in enumerate(residues) if r in active_site]
    if active_indices:
        active_coords = coords[active_indices]
        ax.scatter(active_coords[:, 0], active_coords[:, 1], active_coords[:, 2],
                  c='red', s=100, marker='o', edgecolors='darkred',
                  linewidths=2, label='Active Site', zorder=10)

    # Highlight insertion sites
    if insertion_sites:
        insert_indices = [i for i, r in enumerate(residues) if r in insertion_sites]
        if insert_indices:
            insert_coords = coords[insert_indices]
            ax.scatter(insert_coords[:, 0], insert_coords[:, 1], insert_coords[:, 2],
                      c='green', s=150, marker='^', edgecolors='darkgreen',
                      linewidths=2, label='Insertion Sites', zorder=10, alpha=0.8)

    # Styling
    ax.set_xlabel('X (Å)', fontsize=12)
    ax.set_ylabel('Y (Å)', fontsize=12)
    ax.set_zlabel('Z (Å)', fontsize=12)
    ax.set_title('TdT Structure with Candidate Insertion Sites', fontsize=14, fontweight='bold')

    # Colorbar for B-factors
    cbar = plt.colorbar(scatter, ax=ax, pad=0.1, shrink=0.8)
    cbar.set_label('B-factor (Flexibility)', fontsize=10)

    # Legend
    ax.legend(loc='upper left', fontsize=10)

    # Equal aspect ratio
    max_range = np.array([coords[:, 0].max() - coords[:, 0].min(),
                         coords[:, 1].max() - coords[:, 1].min(),
                         coords[:, 2].max() - coords[:, 2].min()]).max() / 2.0

    mid_x = (coords[:, 0].max() + coords[:, 0].min()) * 0.5
    mid_y = (coords[:, 1].max() + coords[:, 1].min()) * 0.5
    mid_z = (coords[:, 2].max() + coords[:, 2].min()) * 0.5

    ax.set_xlim(mid_x - max_range, mid_x + max_range)
    ax.set_ylim(mid_y - max_range, mid_y + max_range)
    ax.set_zlim(mid_z - max_range, mid_z + max_range)

    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"Saved: {output_file}")
    else:
        plt.show()

    plt.close()


def plot_bfactor_distance_correlation(coords, residues, bfactors,
                                     active_site=[343, 345, 457],
                                     output_file=None):
    """Plot B-factor vs distance from active site."""

    # Calculate distances from active site
    active_indices = [i for i, r in enumerate(residues) if r in active_site]
    if not active_indices:
        print("Active site residues not found")
        return

    active_coords = coords[active_indices]
    active_center = active_coords.mean(axis=0)

    distances = np.linalg.norm(coords - active_center, axis=1)

    # Create plot
    fig, ax = plt.subplots(figsize=(10, 6))

    scatter = ax.scatter(distances, bfactors, c=bfactors, cmap='coolwarm',
                        s=30, alpha=0.6, edgecolors='black', linewidths=0.5)

    # Highlight high B-factor + far from active site (good candidates)
    good_candidates = (bfactors > np.percentile(bfactors, 75)) & (distances > np.percentile(distances, 50))
    if good_candidates.any():
        ax.scatter(distances[good_candidates], bfactors[good_candidates],
                  c='green', s=100, marker='^', edgecolors='darkgreen',
                  linewidths=2, label='High Priority Sites', zorder=10)

    ax.set_xlabel('Distance from Active Site (Å)', fontsize=12)
    ax.set_ylabel('B-factor (Flexibility)', fontsize=12)
    ax.set_title('Insertion Site Selection Criteria', fontsize=14, fontweight='bold')

    # Add guidelines
    ax.axhline(np.percentile(bfactors, 75), color='gray', linestyle='--',
               alpha=0.5, label='75th percentile B-factor')
    ax.axvline(np.percentile(distances, 50), color='gray', linestyle='--',
               alpha=0.5, label='Median distance')

    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.colorbar(scatter, ax=ax, label='B-factor')
    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"Saved: {output_file}")
    else:
        plt.show()

    plt.close()


def main():
    parser = argparse.ArgumentParser(
        description="Simple 3D visualization of TdT structure"
    )
    parser.add_argument('--pdb', type=Path, required=True, help='PDB file')
    parser.add_argument('--insertion-sites', type=str,
                       help='Comma-separated insertion sites (e.g., 146,147,231)')
    parser.add_argument('--analysis-file', type=Path,
                       help='CSV file with insertion site analysis')
    parser.add_argument('--output-dir', type=Path,
                       default=Path(__file__).parent.parent / 'outputs' / 'figures',
                       help='Output directory')

    args = parser.parse_args()

    if not args.pdb.exists():
        print(f"Error: PDB file not found: {args.pdb}")
        return 1

    # Load structure
    print(f"Loading {args.pdb}...")
    coords, residues, bfactors = load_structure(args.pdb)
    print(f"Loaded {len(residues)} residues")

    # Determine insertion sites
    insertion_sites = None
    if args.insertion_sites:
        insertion_sites = [int(x.strip()) for x in args.insertion_sites.split(',')]
    elif args.analysis_file and args.analysis_file.exists():
        df = pd.read_csv(args.analysis_file)
        if 'insertion_score' in df.columns:
            insertion_sites = df.nlargest(5, 'insertion_score')['residue_number'].astype(int).tolist()
            print(f"Loaded top 5 sites: {insertion_sites}")

    # Create output directory
    args.output_dir.mkdir(parents=True, exist_ok=True)
    pdb_id = args.pdb.stem

    # Generate visualizations
    print("\nGenerating 3D structure visualization...")
    plot_structure_3d(coords, residues, bfactors,
                     insertion_sites=insertion_sites,
                     output_file=args.output_dir / f'{pdb_id}_3d_structure.png')

    print("Generating correlation plot...")
    plot_bfactor_distance_correlation(coords, residues, bfactors,
                                     output_file=args.output_dir / f'{pdb_id}_correlation.png')

    print(f"\nVisualization complete! Check {args.output_dir}/")

    return 0


if __name__ == '__main__':
    sys.exit(main())
