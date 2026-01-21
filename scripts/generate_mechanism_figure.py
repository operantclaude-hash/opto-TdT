#!/usr/bin/env python3
"""
generate_mechanism_figure.py

Generate Grant Figure 2: Proposed optogenetic control mechanism
Shows dark state vs. light state with allosteric propagation

Usage:
    python generate_mechanism_figure.py
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge
import numpy as np

def create_mechanism_figure():
    """Create the mechanism schematic for grant application."""

    # Create figure with two panels
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    # =========================================================================
    # Panel A: DARK STATE (TdT Active)
    # =========================================================================
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis('off')

    # Title
    ax1.text(5, 9.5, 'Dark State', fontsize=24, fontweight='bold',
             ha='center', va='top')
    ax1.text(5, 9, 'TdT Active', fontsize=18, ha='center', va='top',
             style='italic', color='darkgreen')

    # Draw TdT protein (simplified)
    # BRCT domain
    brct = FancyBboxPatch((0.5, 5), 2, 2, boxstyle="round,pad=0.1",
                          facecolor='cornflowerblue', edgecolor='black',
                          linewidth=2, alpha=0.8)
    ax1.add_patch(brct)
    ax1.text(1.5, 6, 'BRCT', fontsize=14, ha='center', va='center',
             fontweight='bold', color='white')

    # Core domain
    core = FancyBboxPatch((2.5, 4), 4, 4, boxstyle="round,pad=0.1",
                          facecolor='wheat', edgecolor='black',
                          linewidth=2, alpha=0.8)
    ax1.add_patch(core)
    ax1.text(4.5, 6, 'Catalytic\nCore', fontsize=14, ha='center',
             va='center', fontweight='bold')

    # Active site (red star)
    active_site = Circle((5, 6), 0.3, facecolor='red', edgecolor='darkred',
                         linewidth=2)
    ax1.add_patch(active_site)
    ax1.text(5, 5, 'Active Site', fontsize=10, ha='center', va='top')

    # CBCR domain (compact, dark state)
    cbcr_dark = FancyBboxPatch((7, 5.5), 2, 2.5, boxstyle="round,pad=0.15",
                               facecolor='forestgreen', edgecolor='black',
                               linewidth=2, alpha=0.8)
    ax1.add_patch(cbcr_dark)
    ax1.text(8, 6.75, 'CBCR', fontsize=14, ha='center', va='center',
             fontweight='bold', color='white')
    ax1.text(8, 6.2, '(Dark)', fontsize=10, ha='center', va='center',
             style='italic', color='white')

    # Insertion point/linker
    linker1 = patches.Rectangle((6.5, 6.2), 0.5, 0.6, facecolor='gray',
                                alpha=0.6)
    ax1.add_patch(linker1)
    ax1.text(6.75, 5.5, 'Res 146\nInsertion', fontsize=9, ha='center',
             va='top')

    # DNA substrate
    dna = patches.Rectangle((4, 3), 3, 0.5, facecolor='cyan',
                           edgecolor='darkblue', linewidth=2, alpha=0.7)
    ax1.add_patch(dna)
    ax1.text(5.5, 3.25, 'DNA Substrate', fontsize=10, ha='center',
             va='center', fontweight='bold')

    # Arrow showing activity
    arrow1 = FancyArrowPatch((5.5, 4.5), (5.5, 3.6),
                            arrowstyle='->', mutation_scale=30,
                            linewidth=3, color='darkgreen')
    ax1.add_patch(arrow1)
    ax1.text(6.3, 4, 'Active\nNucleotide\nAddition', fontsize=11,
             ha='left', va='center', color='darkgreen', fontweight='bold')

    # =========================================================================
    # Panel B: LIGHT STATE (TdT Inactive)
    # =========================================================================
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')

    # Title
    ax2.text(5, 9.5, 'Light State (Red/Far-Red)', fontsize=24,
             fontweight='bold', ha='center', va='top')
    ax2.text(5, 9, 'TdT Inactive', fontsize=18, ha='center', va='top',
             style='italic', color='darkred')

    # Light photons
    for i, x in enumerate([7.5, 8, 8.5]):
        for j, y in enumerate([8.5, 8.8, 9.1]):
            if (i + j) % 2 == 0:
                ax2.plot(x, y, '*', color='red', markersize=15)
    ax2.text(8.8, 8.3, 'hν', fontsize=16, ha='left', va='center',
             color='red', fontweight='bold', style='italic')

    # Draw TdT protein (same as Panel A)
    brct2 = FancyBboxPatch((0.5, 5), 2, 2, boxstyle="round,pad=0.1",
                           facecolor='cornflowerblue', edgecolor='black',
                           linewidth=2, alpha=0.8)
    ax2.add_patch(brct2)
    ax2.text(1.5, 6, 'BRCT', fontsize=14, ha='center', va='center',
             fontweight='bold', color='white')

    # Core domain (slightly distorted to show allosteric effect)
    core2 = FancyBboxPatch((2.5, 4), 4, 4, boxstyle="round,pad=0.1",
                           facecolor='wheat', edgecolor='black',
                           linewidth=2, alpha=0.6, linestyle='--')
    ax2.add_patch(core2)
    ax2.text(4.5, 6, 'Catalytic\nCore', fontsize=14, ha='center',
             va='center', fontweight='bold', alpha=0.7)

    # Active site (red X to show inactivation)
    ax2.plot([4.8, 5.2], [5.8, 6.2], 'r-', linewidth=4)
    ax2.plot([4.8, 6.2], [6.2, 5.8], 'r-', linewidth=4)
    ax2.text(5, 5, 'Disrupted\nActive Site', fontsize=10, ha='center',
             va='top', color='darkred', fontweight='bold')

    # CBCR domain (extended, light state)
    cbcr_light = FancyBboxPatch((6.8, 4.5), 2.5, 4, boxstyle="round,pad=0.15",
                                facecolor='orangered', edgecolor='black',
                                linewidth=2, alpha=0.8)
    ax2.add_patch(cbcr_light)
    ax2.text(8.05, 6.5, 'CBCR', fontsize=14, ha='center', va='center',
             fontweight='bold', color='white')
    ax2.text(8.05, 5.9, '(Light)', fontsize=10, ha='center', va='center',
             style='italic', color='white')

    # Insertion point/linker (stretched)
    linker2 = patches.Rectangle((6.3, 6.2), 0.5, 0.6, facecolor='gray',
                                alpha=0.6)
    ax2.add_patch(linker2)
    ax2.text(6.55, 5.5, 'Res 146\nInsertion', fontsize=9, ha='center',
             va='top')

    # Allosteric propagation arrows
    arrow_allosteric = FancyArrowPatch((6.5, 6.5), (5.5, 6.5),
                                      arrowstyle='->', mutation_scale=30,
                                      linewidth=3, color='orange',
                                      linestyle='--')
    ax2.add_patch(arrow_allosteric)
    ax2.text(6, 7, 'Allosteric\nPropagation', fontsize=11, ha='center',
             va='bottom', color='orange', fontweight='bold')

    # DNA substrate (same position but no activity)
    dna2 = patches.Rectangle((4, 3), 3, 0.5, facecolor='cyan',
                            edgecolor='darkblue', linewidth=2, alpha=0.7)
    ax2.add_patch(dna2)
    ax2.text(5.5, 3.25, 'DNA Substrate', fontsize=10, ha='center',
             va='center', fontweight='bold')

    # X showing no activity
    ax2.plot([5.3, 5.7], [3.7, 4.3], 'r-', linewidth=4)
    ax2.plot([5.3, 4.3], [5.7, 3.7], 'r-', linewidth=4)
    ax2.text(6.3, 4, 'No\nNucleotide\nAddition', fontsize=11, ha='left',
             va='center', color='darkred', fontweight='bold')

    # =========================================================================
    # Add connecting arrow between panels
    # =========================================================================
    fig.text(0.5, 0.05, 'Red/Far-Red Light →', fontsize=18, ha='center',
             fontweight='bold', color='red')

    # =========================================================================
    # Legend
    # =========================================================================
    legend_x = 0.5
    legend_y = 0.12

    fig.text(legend_x - 0.15, legend_y, '■', fontsize=20,
             color='cornflowerblue', ha='center')
    fig.text(legend_x - 0.1, legend_y, 'BRCT Domain', fontsize=10,
             ha='left', va='center')

    fig.text(legend_x - 0.15, legend_y - 0.03, '■', fontsize=20,
             color='wheat', ha='center')
    fig.text(legend_x - 0.1, legend_y - 0.03, 'Catalytic Core',
             fontsize=10, ha='left', va='center')

    fig.text(legend_x, legend_y, '■', fontsize=20, color='forestgreen',
             ha='center')
    fig.text(legend_x + 0.05, legend_y, 'CBCR (Dark)', fontsize=10,
             ha='left', va='center')

    fig.text(legend_x, legend_y - 0.03, '■', fontsize=20,
             color='orangered', ha='center')
    fig.text(legend_x + 0.05, legend_y - 0.03, 'CBCR (Light)',
             fontsize=10, ha='left', va='center')

    fig.text(legend_x + 0.15, legend_y, '●', fontsize=20, color='red',
             ha='center')
    fig.text(legend_x + 0.2, legend_y, 'Active Site', fontsize=10,
             ha='left', va='center')

    fig.text(legend_x + 0.15, legend_y - 0.03, '■', fontsize=20,
             color='cyan', ha='center')
    fig.text(legend_x + 0.2, legend_y - 0.03, 'DNA Substrate',
             fontsize=10, ha='left', va='center')

    plt.tight_layout()

    return fig


def main():
    print("Generating Grant Figure 2: Mechanism Schematic...")

    fig = create_mechanism_figure()

    # Save at publication quality
    output_file = Path(__file__).parent.parent / 'outputs' / 'figures' / 'Grant_Fig2_mechanism_schematic.png'
    output_file.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(output_file, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"Saved: {output_file}")

    # Also save as PDF for vector graphics
    output_pdf = output_file.with_suffix('.pdf')
    fig.savefig(output_pdf, bbox_inches='tight', facecolor='white')
    print(f"Saved: {output_pdf}")

    print("\nFigure 2 complete!")
    print("Shows:")
    print("  - Dark state: CBCR compact, TdT active")
    print("  - Light state: CBCR extended, allosteric inhibition of TdT")
    print("  - Allosteric propagation pathway")

    return 0


if __name__ == '__main__':
    from pathlib import Path
    import sys
    sys.exit(main())
