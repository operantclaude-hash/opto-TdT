# TdT Optogenetic Switch Modeling Framework

A computational framework for designing and modeling optogenetically-controlled Terminal deoxynucleotidyl Transferase (TdT) for in-cell applications.

## Project Overview

This project aims to:
1. Visualize bovine TdT structure and identify permissive insertion sites
2. Model the insertion of red/far-red optogenetic switches into the TdT structure
3. Generate publication-quality figures for NIH grant applications

## Background

**Terminal deoxynucleotidyl Transferase (TdT):**
- Template-independent DNA polymerase that adds nucleotides to 3' ends
- Target: Bovine TdT (best structural data available)
- Key PDB structures: 4I27, 1JMS, 1KEJ, 4LLF
- Structural domains: BRCT domain, catalytic core, Loop1, Lasso region
- Goal: Identify sites where domain insertion would disrupt activity only when optogenetic switch is activated

**Optogenetic Switches (red/far-red, small, oxygen-independent):**
- Cyanobacteriochrome domains (e.g., AnPixJg2, NpR3784)
- Bacteriophytochrome domains (DrBphP variants)
- Red-shifted LOV variants
- Priority: small size, oxygen-independent, single-component systems

## Project Structure

```
tdt_optogenetic_modeling/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── structures/               # PDB files
├── scripts/                  # Analysis scripts
│   ├── fetch_structures.py
│   ├── analyze_flexibility.py
│   ├── identify_insertion_sites.py
│   ├── visualize_structure.py
│   └── model_insertion.py
├── pymol_scripts/            # PyMOL .pml visualization scripts
├── chimera_scripts/          # ChimeraX .cxc scripts
├── outputs/
│   ├── figures/              # Publication-quality figures
│   └── analysis/             # Analysis results
├── notebooks/                # Jupyter notebooks
└── venv/                     # Python virtual environment
```

## Installation

### 1. Set up Python environment

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. External Tools (Optional but Recommended)

- **PyMOL**: For molecular visualization
  - Open-source: `conda install -c conda-forge pymol-open-source`
  - Commercial: Download from [pymol.org](https://pymol.org)

- **ChimeraX**: Alternative visualization tool
  - Download from [UCSF ChimeraX](https://www.cgl.ucsf.edu/chimerax/)

- **AlphaFold2/ColabFold**: For structure prediction (optional)
  - Use [ColabFold](https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb) for easy access

## Quick Start

### Step 1: Download TdT Structures

```bash
python scripts/fetch_structures.py
```

This will download the following PDB structures:
- 4I27 (Bovine TdT - primary target)
- 1JMS (Bovine TdT)
- 1KEJ (Bovine TdT)
- 4LLF (Bovine TdT)
- 4QZ9 (Human TdT)

### Step 2: Analyze Flexibility and Identify Insertion Sites

```bash
python scripts/analyze_flexibility.py --pdb structures/4I27.pdb
```

This performs:
- B-factor analysis (flexibility)
- Secondary structure mapping
- Solvent accessibility calculation
- Distance from active site calculation

### Step 3: Visualize Structure

```bash
python scripts/visualize_structure.py --pdb structures/4I27.pdb
```

Or use PyMOL directly:
```bash
pymol pymol_scripts/tdt_visualization.pml
```

### Step 4: Generate Figures

```bash
python scripts/visualize_structure.py --pdb structures/4I27.pdb --export-figures
```

## Key TdT Residues (Bovine Numbering)

**Catalytic residues:**
- D343, D345, E457 (catalytic triad)

**Metal binding:**
- D343, D345, D434

**DNA binding:**
- Loop1 region (~380-400)

**Target regions for insertion:**
- Loop1 (involved in DNA binding)
- Lasso region
- BRCT domain linker
- Surface-exposed loops distant from active site

## Candidate Optogenetic Domains

1. **AnPixJg2** (cyanobacteriochrome)
   - ~150 residues
   - Red/green switching
   - Oxygen-independent

2. **DrBphP-PCM** (bacteriophytochrome)
   - ~300 residues (can use smaller fragments)
   - Far-red/red switching

3. **Red-shifted LOV variants**
   - ~100 residues
   - Smaller alternative

## Analysis Pipeline

1. **Structure Preparation**: Download and align TdT structures
2. **Flexibility Analysis**: B-factors, RMSF, secondary structure
3. **Site Identification**: Rank candidate insertion sites
4. **Visualization**: Generate figures highlighting candidate sites
5. **Modeling**: Insert optogenetic domain with linkers
6. **Structure Prediction**: Use AlphaFold2 for full chimera prediction (optional)

## Output Files

- `outputs/analysis/insertion_sites_ranked.csv` - Ranked candidate sites
- `outputs/analysis/bfactor_analysis.csv` - B-factor data
- `outputs/figures/tdt_overview.png` - Overall structure
- `outputs/figures/active_site.png` - Active site close-up
- `outputs/figures/candidate_sites.png` - Insertion site candidates
- `outputs/figures/insertion_model.png` - Modeled insertion

## Citation

If you use this framework, please cite:
- TdT structures from PDB (4I27, 1JMS, 1KEJ, 4LLF)
- BioPython: Cock et al. (2009) Bioinformatics
- PyMOL: The PyMOL Molecular Graphics System, Schrödinger, LLC
- ChimeraX: Pettersen et al. (2021) Protein Sci.

## Contributing

This is a research project. Feel free to extend and modify as needed.

## License

MIT License - Free for academic and commercial use

## Contact

For questions or collaborations, please open an issue on the repository.

## Acknowledgments

- NIH for grant support
- PDB for structural data
- Open-source bioinformatics community
