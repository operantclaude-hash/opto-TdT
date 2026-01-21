# TdT Optogenetic Modeling - Quick Start Guide

## Current Status ✓

Your project is fully set up and ready to use!

### What's Already Done:
- ✓ Virtual environment created and dependencies installed
- ✓ 5 TdT structures downloaded from PDB
- ✓ Flexibility analysis completed on 4I27
- ✓ Top 5 insertion sites identified
- ✓ Python-based visualizations generated
- ✓ ChimeraX scripts ready to run

## View Your Results Right Now

### 1. Analysis Results
```bash
# Open the CSV with insertion site rankings
open outputs/analysis/4I27_insertion_sites.csv

# View analysis plots
open outputs/analysis/4I27_bfactor_profile.png
open outputs/analysis/4I27_insertion_scores.png
```

### 2. Python Visualizations (Already Generated)
```bash
# 3D structure view
open outputs/figures/4I27_3d_structure.png

# Correlation plot
open outputs/figures/4I27_correlation.png
```

## Install ChimeraX (5 minutes)

1. Download: https://www.cgl.ucsf.edu/chimerax/download.html
2. Install the `.dmg` to Applications
3. Open Applications and launch ChimeraX

## Generate Publication Figures with ChimeraX

Once ChimeraX is installed:

### Method 1: From ChimeraX GUI
```
1. Open ChimeraX
2. File → Open
3. Navigate to: protein_modeling/chimera_scripts/
4. Open: 4I27_with_insertion_sites.cxc
5. Wait for figures to generate (~1 minute)
```

### Method 2: From Terminal (after installation)
```bash
cd /Users/jeremylinsley/Documents/protein_modeling

# Create alias for easy access
alias chimerax='/Applications/ChimeraX.app/Contents/MacOS/ChimeraX'

# Run the custom script with your top 5 sites
chimerax chimera_scripts/4I27_with_insertion_sites.cxc
```

This will automatically generate 5 publication-quality figures:
- Overview with all sites highlighted
- Close-up of top insertion site (residue 146)
- Active site in context
- Surface representation
- Two-panel comparison

## Top 5 Insertion Site Candidates

Based on flexibility, distance from active site, and solvent accessibility:

| Rank | Residue | Type | Score | Distance from Active Site |
|------|---------|------|-------|---------------------------|
| 1    | 146     | ALA  | 0.539 | 28.2 Å                    |
| 2    | 147     | VAL  | 0.479 | 24.4 Å                    |
| 3    | 231     | ASP  | 0.456 | 34.2 Å                    |
| 4    | 230     | GLU  | 0.447 | 33.8 Å                    |
| 5    | 281     | LYS  | 0.439 | 31.0 Å                    |

**Active Site Residues:** D343, D345, E457

## Re-run Analysis Anytime

```bash
# Activate environment
cd /Users/jeremylinsley/Documents/protein_modeling
source venv/bin/activate

# Analyze any structure
python scripts/analyze_flexibility.py --pdb structures/1JMS.pdb --plot

# Generate Python visualization
python scripts/visualize_3d_basic.py --pdb structures/1JMS.pdb \
  --analysis-file outputs/analysis/1JMS_insertion_sites.csv
```

## Next Steps

### For Grant Figures:
1. Run the ChimeraX scripts to get high-quality renders
2. Edit figures in Illustrator/Inkscape if needed
3. Add figure panels and labels

### For Deeper Analysis:
1. Compare multiple TdT structures (1JMS, 1KEJ, 4LLF)
2. Model optogenetic domain insertion at top sites
3. Run AlphaFold2 predictions of chimeric constructs

### For Experimental Design:
1. Design primers for site-directed mutagenesis
2. Plan linker sequences (GSGSGS repeats)
3. Choose optogenetic domain (AnPixJg2, DrBphP, etc.)

## Project Structure

```
protein_modeling/
├── structures/           # PDB files (5 TdT structures)
├── scripts/             # Python analysis scripts
├── pymol_scripts/       # PyMOL visualization scripts
├── chimera_scripts/     # ChimeraX scripts (ready to run!)
├── outputs/
│   ├── figures/        # Generated figures
│   └── analysis/       # CSV results and plots
├── notebooks/          # For interactive analysis
└── venv/              # Python environment
```

## Troubleshooting

**ChimeraX command not found?**
```bash
# Use full path or create alias
/Applications/ChimeraX.app/Contents/MacOS/ChimeraX script.cxc
```

**Need to reactivate environment?**
```bash
cd /Users/jeremylinsley/Documents/protein_modeling
source venv/bin/activate
```

**Want to analyze different structures?**
```bash
# Download additional structures
python scripts/fetch_structures.py --pdb-ids 2COE 5TDW --summary

# Analyze them
python scripts/analyze_flexibility.py --pdb structures/2COE.pdb --plot
```

## Help & Documentation

- Full project documentation: [README.md](README.md)
- ChimeraX installation: [INSTALL_CHIMERAX.md](INSTALL_CHIMERAX.md)
- Analysis results: `outputs/analysis/`
- Figures: `outputs/figures/`

Ready to go! 🚀
