#!/usr/bin/env python3
"""
Generate mechanistic figure showing optogenetic control mechanism.
Shows how CBCR insertion at site 146-147 disrupts brooch-mediated ring architecture.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge, Rectangle
import numpy as np

# Set up figure
fig = plt.figure(figsize=(16, 10))

# Color scheme
COLOR_TDT_INDEX = '#6495ED'  # Cornflower blue
COLOR_TDT_FINGERS = '#F5DEB3'  # Wheat
COLOR_TDT_PALM = '#D2B48C'  # Tan
COLOR_TDT_THUMB = '#F08080'  # Light coral
COLOR_CBCR = '#228B22'  # Forest green
COLOR_ACTIVE_SITE = '#DC143C'  # Crimson
COLOR_BROOCH = '#FF00FF'  # Magenta
COLOR_DNTP = '#FFD700'  # Gold
COLOR_DNA = '#4169E1'  # Royal blue

# =============================================================================
# Panel A: Dark State (CBCR Compact - TdT ACTIVE)
# =============================================================================
ax1 = plt.subplot(2, 3, 1)
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 10)
ax1.set_aspect('equal')
ax1.axis('off')
ax1.set_title('DARK STATE: TdT ACTIVE', fontsize=14, fontweight='bold', pad=20)

# Draw ring architecture (closed conformation)
# Index finger (left)
index_dark = FancyBboxPatch((1, 3), 2, 4, boxstyle="round,pad=0.1",
                            facecolor=COLOR_TDT_INDEX, edgecolor='black', linewidth=2)
ax1.add_patch(index_dark)
ax1.text(2, 5, 'Index\nFinger', ha='center', va='center', fontsize=10, fontweight='bold')

# Thumb (right)
thumb_dark = FancyBboxPatch((7, 3), 2, 4, boxstyle="round,pad=0.1",
                           facecolor=COLOR_TDT_THUMB, edgecolor='black', linewidth=2)
ax1.add_patch(thumb_dark)
ax1.text(8, 5, 'Thumb', ha='center', va='center', fontsize=10, fontweight='bold')

# Palm (bottom)
palm_dark = FancyBboxPatch((3, 0.5), 4, 2.5, boxstyle="round,pad=0.1",
                          facecolor=COLOR_TDT_PALM, edgecolor='black', linewidth=2)
ax1.add_patch(palm_dark)
ax1.text(5, 1.7, 'Palm', ha='center', va='center', fontsize=10, fontweight='bold')

# Fingers (top)
fingers_dark = FancyBboxPatch((3, 7), 4, 2, boxstyle="round,pad=0.1",
                             facecolor=COLOR_TDT_FINGERS, edgecolor='black', linewidth=2)
ax1.add_patch(fingers_dark)
ax1.text(5, 8, 'Fingers', ha='center', va='center', fontsize=10, fontweight='bold')

# Brooch (connecting index and thumb) - INTACT
brooch_dark = FancyBboxPatch((4.5, 4.5), 1, 1, boxstyle="round,pad=0.05",
                            facecolor=COLOR_BROOCH, edgecolor='black', linewidth=2)
ax1.add_patch(brooch_dark)
ax1.text(5, 5, 'Brooch', ha='center', va='center', fontsize=8, fontweight='bold', color='white')

# CBCR domain (compact, dark state) at site 146-147
cbcr_dark_compact = Circle((2, 7.5), 0.4, facecolor=COLOR_CBCR, edgecolor='black', linewidth=2)
ax1.add_patch(cbcr_dark_compact)
ax1.text(2, 7.5, 'CBCR', ha='center', va='center', fontsize=7, fontweight='bold', color='white')
ax1.text(2, 6.5, '(compact)', ha='center', va='center', fontsize=7, style='italic')

# Active site
active_site_dark = Circle((5, 2.2), 0.3, facecolor=COLOR_ACTIVE_SITE, edgecolor='black', linewidth=2)
ax1.add_patch(active_site_dark)
ax1.text(5, 2.2, '★', ha='center', va='center', fontsize=14, color='white')

# dNTP access channel (OPEN)
ax1.annotate('', xy=(5, 7.5), xytext=(5, 3.5),
            arrowprops=dict(arrowstyle='->', lw=3, color=COLOR_DNTP))
ax1.text(5.5, 5.5, 'dNTP\nAccess', ha='left', va='center', fontsize=9,
        fontweight='bold', color=COLOR_DNTP)

# DNA primer
dna_dark = Rectangle((3.5, 1.5), 3, 0.3, facecolor=COLOR_DNA, edgecolor='black', linewidth=1)
ax1.add_patch(dna_dark)
ax1.text(5, 1.1, 'DNA Primer', ha='center', va='top', fontsize=8)

# Status indicator
ax1.text(5, 9.5, '✓ Ring Intact', ha='center', va='center', fontsize=11,
        fontweight='bold', color='green',
        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))

# =============================================================================
# Panel B: Light State (CBCR Extended - TdT INACTIVE)
# =============================================================================
ax2 = plt.subplot(2, 3, 2)
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 10)
ax2.set_aspect('equal')
ax2.axis('off')
ax2.set_title('LIGHT STATE: TdT INACTIVE', fontsize=14, fontweight='bold', pad=20)

# Index finger (moved left due to brooch disruption)
index_light = FancyBboxPatch((0.5, 3), 2, 4, boxstyle="round,pad=0.1",
                            facecolor=COLOR_TDT_INDEX, edgecolor='black', linewidth=2, linestyle='--')
ax2.add_patch(index_light)
ax2.text(1.5, 5, 'Index\nFinger', ha='center', va='center', fontsize=10, fontweight='bold')

# Thumb (in original position)
thumb_light = FancyBboxPatch((7, 3), 2, 4, boxstyle="round,pad=0.1",
                           facecolor=COLOR_TDT_THUMB, edgecolor='black', linewidth=2)
ax2.add_patch(thumb_light)
ax2.text(8, 5, 'Thumb', ha='center', va='center', fontsize=10, fontweight='bold')

# Palm
palm_light = FancyBboxPatch((3, 0.5), 4, 2.5, boxstyle="round,pad=0.1",
                          facecolor=COLOR_TDT_PALM, edgecolor='black', linewidth=2)
ax2.add_patch(palm_light)
ax2.text(5, 1.7, 'Palm', ha='center', va='center', fontsize=10, fontweight='bold')

# Fingers
fingers_light = FancyBboxPatch((3, 7), 4, 2, boxstyle="round,pad=0.1",
                             facecolor=COLOR_TDT_FINGERS, edgecolor='black', linewidth=2)
ax2.add_patch(fingers_light)
ax2.text(5, 8, 'Fingers', ha='center', va='center', fontsize=10, fontweight='bold')

# Brooch disrupted (broken connection)
ax2.plot([2.5, 4], [5, 5], 'r--', linewidth=3, label='Broken')
ax2.text(3.25, 5.5, 'Brooch\nDISRUPTED', ha='center', va='bottom', fontsize=8,
        fontweight='bold', color='red')

# CBCR domain (extended, light state) - STERICALLY BLOCKS brooch-thumb contact
cbcr_light_extended = FancyBboxPatch((2.5, 4.5), 1.5, 1, boxstyle="round,pad=0.05",
                                    facecolor=COLOR_CBCR, edgecolor='black', linewidth=2)
ax2.add_patch(cbcr_light_extended)
ax2.text(3.25, 5, 'CBCR', ha='center', va='center', fontsize=8, fontweight='bold', color='white')
ax2.text(3.25, 3.9, '(extended)', ha='center', va='center', fontsize=7, style='italic')

# Active site (unchanged position)
active_site_light = Circle((5, 2.2), 0.3, facecolor=COLOR_ACTIVE_SITE, edgecolor='black', linewidth=2)
ax2.add_patch(active_site_light)
ax2.text(5, 2.2, '★', ha='center', va='center', fontsize=14, color='white')

# dNTP access channel (BLOCKED by ring opening)
ax2.annotate('', xy=(5, 7.5), xytext=(5, 3.5),
            arrowprops=dict(arrowstyle='->', lw=3, color='gray', linestyle='--'))
ax2.plot([4.5, 5.5], [5.5, 5.5], 'r', linewidth=4)  # Block symbol
ax2.text(5.5, 5.5, 'dNTP\nBLOCKED', ha='left', va='center', fontsize=9,
        fontweight='bold', color='red')

# DNA primer
dna_light = Rectangle((3.5, 1.5), 3, 0.3, facecolor=COLOR_DNA, edgecolor='black', linewidth=1)
ax2.add_patch(dna_light)
ax2.text(5, 1.1, 'DNA Primer', ha='center', va='top', fontsize=8)

# Status indicator
ax2.text(5, 9.5, '✗ Ring Opened', ha='center', va='center', fontsize=11,
        fontweight='bold', color='red',
        bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.7))

# =============================================================================
# Panel C: Light Control (Red/Far-Red Switching)
# =============================================================================
ax3 = plt.subplot(2, 3, 3)
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 10)
ax3.set_aspect('equal')
ax3.axis('off')
ax3.set_title('Photoswitching Control', fontsize=14, fontweight='bold', pad=20)

# CBCR domain states
# Compact state (top)
cbcr_compact = Circle((3, 7), 1, facecolor=COLOR_CBCR, edgecolor='black', linewidth=2)
ax3.add_patch(cbcr_compact)
ax3.text(3, 7, 'CBCR\nCompact', ha='center', va='center', fontsize=9, fontweight='bold', color='white')

# Extended state (bottom)
cbcr_extended = FancyBboxPatch((2, 2), 2, 1.5, boxstyle="round,pad=0.1",
                              facecolor=COLOR_CBCR, edgecolor='black', linewidth=2)
ax3.add_patch(cbcr_extended)
ax3.text(3, 2.75, 'CBCR\nExtended', ha='center', va='center', fontsize=9, fontweight='bold', color='white')

# Red light arrow (compact → extended)
ax3.annotate('', xy=(3, 4), xytext=(3, 6),
            arrowprops=dict(arrowstyle='->', lw=4, color='red'))
ax3.text(3.5, 5, 'Red Light\n(660 nm)', ha='left', va='center', fontsize=10,
        fontweight='bold', color='red')

# Far-red light arrow (extended → compact)
ax3.annotate('', xy=(3, 6), xytext=(3, 4),
            arrowprops=dict(arrowstyle='->', lw=4, color='darkred'))
ax3.text(2.5, 5, 'Far-Red\n(720 nm)', ha='right', va='center', fontsize=10,
        fontweight='bold', color='darkred')

# Activity indicator
ax3.text(7, 7, 'TdT Activity:', ha='center', va='center', fontsize=11, fontweight='bold')
ax3.text(7, 6, '■ ON (Dark)', ha='center', va='center', fontsize=10, color='green',
        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))
ax3.text(7, 3, '■ OFF (Light)', ha='center', va='center', fontsize=10, color='red',
        bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.7))

# Reversibility indicator
ax3.text(5, 0.5, 'Fully Reversible', ha='center', va='center', fontsize=12,
        fontweight='bold', style='italic',
        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.5))

# =============================================================================
# Panel D: Brooch Mechanism Detail
# =============================================================================
ax4 = plt.subplot(2, 3, 4)
ax4.set_xlim(0, 10)
ax4.set_ylim(0, 10)
ax4.set_aspect('equal')
ax4.axis('off')
ax4.set_title('Brooch Interface (Residues 141-145)', fontsize=12, fontweight='bold', pad=20)

# Brooch residues (YACQR)
residues = ['Y141', 'A142', 'C143', 'Q144', 'R145']
positions = [(2, 5), (3, 5.5), (4, 6), (5, 6.5), (6, 7)]
for i, (res, pos) in enumerate(zip(residues, positions)):
    circle = Circle(pos, 0.4, facecolor=COLOR_BROOCH, edgecolor='black', linewidth=2)
    ax4.add_patch(circle)
    ax4.text(pos[0], pos[1], res, ha='center', va='center', fontsize=8,
            fontweight='bold', color='white')

# Index finger connection
ax4.text(1, 4, 'Index Finger\n(N-term)', ha='center', va='center', fontsize=9, fontweight='bold')
ax4.annotate('', xy=(1.8, 4.8), xytext=(1, 4),
            arrowprops=dict(arrowstyle='->', lw=2, color=COLOR_TDT_INDEX))

# Thumb connection
ax4.text(8, 8, 'Thumb\n(LGL region)', ha='center', va='center', fontsize=9, fontweight='bold')
ax4.annotate('', xy=(6.2, 7.2), xytext=(7.8, 7.8),
            arrowprops=dict(arrowstyle='->', lw=2, color=COLOR_TDT_THUMB))

# Insertion site 146-147
insertion = Rectangle((6.5, 7.5), 1.5, 1, facecolor='lightgreen', edgecolor='darkgreen',
                      linewidth=3, linestyle='--')
ax4.add_patch(insertion)
ax4.text(7.25, 8, 'Site\n146-147', ha='center', va='center', fontsize=9,
        fontweight='bold', color='darkgreen')

# Steric clash indication
ax4.plot([6.5, 6], [7.5, 7], 'r--', linewidth=2)
ax4.text(6.25, 7.25, 'CBCR\nclash', ha='center', va='center', fontsize=7,
        color='red', style='italic')

# Ring formation indicator
ax4.annotate('', xy=(2, 4.5), xytext=(6, 7.5),
            arrowprops=dict(arrowstyle='<->', lw=2, color='green', linestyle='--'))
ax4.text(4, 6, 'Ring\nClosure', ha='center', va='center', fontsize=9,
        fontweight='bold', color='green')

# Conservation note
ax4.text(5, 2, 'Highly Conserved Across Species', ha='center', va='center',
        fontsize=10, fontweight='bold', style='italic',
        bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

# =============================================================================
# Panel E: Predicted Activity Profile
# =============================================================================
ax5 = plt.subplot(2, 3, 5)
time = np.linspace(0, 60, 200)

# Simulate activity switching
activity = np.ones_like(time) * 100  # Start high
activity[40:80] = 20  # Red light pulse → low activity
activity[120:160] = 100  # Far-red → recovery
activity[80:120] = 20 + (np.linspace(0, 1, 40) * 0)  # Stay low
activity[160:] = 100  # Stay high

# Add noise for realism
activity += np.random.normal(0, 3, len(time))

ax5.plot(time, activity, linewidth=3, color='darkblue')
ax5.fill_between(time, 0, activity, alpha=0.3, color='blue')

# Mark light pulses
ax5.axvspan(10, 20, alpha=0.3, color='red', label='Red Light (660 nm)')
ax5.axvspan(30, 40, alpha=0.3, color='darkred', label='Far-Red (720 nm)')

ax5.set_xlabel('Time (min)', fontsize=12, fontweight='bold')
ax5.set_ylabel('TdT Activity (%)', fontsize=12, fontweight='bold')
ax5.set_title('Predicted Optogenetic Control', fontsize=12, fontweight='bold')
ax5.set_xlim(0, 60)
ax5.set_ylim(0, 120)
ax5.grid(True, alpha=0.3)
ax5.legend(loc='upper right', fontsize=9)

# Annotations
ax5.annotate('Dark State\n(Active)', xy=(5, 100), xytext=(5, 110),
            ha='center', fontsize=9, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))
ax5.annotate('Light State\n(Inactive)', xy=(25, 20), xytext=(25, 50),
            ha='center', fontsize=9, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.7),
            arrowprops=dict(arrowstyle='->', lw=2, color='red'))

# =============================================================================
# Panel F: Domain Architecture Summary
# =============================================================================
ax6 = plt.subplot(2, 3, 6)
ax6.set_xlim(0, 10)
ax6.set_ylim(0, 10)
ax6.set_aspect('equal')
ax6.axis('off')
ax6.set_title('TdT Domain Architecture', fontsize=12, fontweight='bold', pad=20)

# Linear domain map
domains = [
    ('BRCT', 0.5, 1.5, 'lightgray'),
    ('Index', 1.5, 3.5, COLOR_TDT_INDEX),
    ('Fingers', 3.5, 5, COLOR_TDT_FINGERS),
    ('Palm', 5, 7, COLOR_TDT_PALM),
    ('Thumb', 7, 9.5, COLOR_TDT_THUMB)
]

y_pos = 7
for name, start, end, color in domains:
    width = end - start
    rect = Rectangle((start, y_pos-0.3), width, 0.6, facecolor=color,
                     edgecolor='black', linewidth=2)
    ax6.add_patch(rect)
    ax6.text((start+end)/2, y_pos, name, ha='center', va='center',
            fontsize=9, fontweight='bold')

# Residue numbers
ax6.text(0.5, y_pos-0.8, '1', ha='center', fontsize=8)
ax6.text(1.5, y_pos-0.8, '130', ha='center', fontsize=8)
ax6.text(3.5, y_pos-0.8, '243', ha='center', fontsize=8)
ax6.text(5, y_pos-0.8, '303', ha='center', fontsize=8)
ax6.text(7, y_pos-0.8, '452', ha='center', fontsize=8)
ax6.text(9.5, y_pos-0.8, '510', ha='center', fontsize=8)

# Mark insertion site
arrow_y = y_pos + 0.8
ax6.annotate('', xy=(1.6, y_pos+0.3), xytext=(1.6, arrow_y),
            arrowprops=dict(arrowstyle='->', lw=3, color='darkgreen'))
ax6.text(1.6, arrow_y+0.3, 'Site 146-147\nCBCR Insertion', ha='center', va='bottom',
        fontsize=9, fontweight='bold', color='darkgreen',
        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))

# Mark active site
ax6.annotate('', xy=(5.8, y_pos+0.3), xytext=(5.8, arrow_y),
            arrowprops=dict(arrowstyle='->', lw=3, color=COLOR_ACTIVE_SITE))
ax6.text(5.8, arrow_y+0.3, 'Active Site\n(D343, D345, E457)', ha='center', va='bottom',
        fontsize=9, fontweight='bold', color=COLOR_ACTIVE_SITE,
        bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.7))

# Key features table
features_y = 4
features = [
    '• Brooch (141-145): Index-Thumb coupling',
    '• Site 146-147: Post-brooch, high flexibility',
    '• Distance to active site: ~28 Å',
    '• Mechanism: Ring destabilization',
    '• Expected fold-change: 5-10x'
]
for i, feat in enumerate(features):
    ax6.text(0.5, features_y - i*0.6, feat, ha='left', va='top', fontsize=9)

# Overall title
fig.suptitle('Optogenetic Control of TdT via CBCR Insertion at Site 146-147\nBrooch-Mediated Ring Destabilization Mechanism',
            fontsize=16, fontweight='bold', y=0.98)

plt.tight_layout(rect=[0, 0, 1, 0.96])

# Save figure
output_dir = '/Users/jeremylinsley/Documents/protein_modeling/outputs/figures'
plt.savefig(f'{output_dir}/Grant_Mechanistic_Figure_Detailed.png', dpi=300, bbox_inches='tight')
plt.savefig(f'{output_dir}/Grant_Mechanistic_Figure_Detailed.pdf', bbox_inches='tight')

print("✓ Mechanistic figure generated:")
print(f"  - {output_dir}/Grant_Mechanistic_Figure_Detailed.png")
print(f"  - {output_dir}/Grant_Mechanistic_Figure_Detailed.pdf")

plt.show()
