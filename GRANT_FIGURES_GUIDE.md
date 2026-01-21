# Grant Figure Generation Guide

Complete guide for generating all three grant figures for NIH application.

## Figure 1: TdT Domain Architecture with Insertion Sites

### Generate with ChimeraX:

```bash
cd /Users/jeremylinsley/Documents/protein_modeling
chimerax chimera_scripts/grant_figure1_domain_architecture.cxc
```

Or in ChimeraX GUI:
```
File → Open → chimera_scripts/grant_figure1_domain_architecture.cxc
```

### Output:
Creates 4 panels (A-D) in `outputs/figures/`:
- **Panel A**: Front view - overall domain architecture
- **Panel B**: Side view - 90° rotation
- **Panel C**: Top view - spatial relationships
- **Panel D**: Close-up - insertion site 146 relative to active site

### Color Scheme:
- **BRCT domain**: Cornflower blue
- **Catalytic core**: Wheat
- **Active site**: Red sticks (D343, D345, E457)
- **Insertion sites**: Green spheres (graded by priority)
  - Brightest green = Site 146 (best candidate)
  - Darker greens = Sites 147, 230, 231, 281

### Resolution:
All images: 3000×3000 pixels at 300 DPI (publication ready)

---

## Figure 2: Proposed Optogenetic Control Mechanism

### Generate with Python:

```bash
cd /Users/jeremylinsley/Documents/protein_modeling
source venv/bin/activate
python scripts/generate_mechanism_figure.py
```

### Output:
Creates in `outputs/figures/`:
- **Grant_Fig2_mechanism_schematic.png** (300 DPI raster)
- **Grant_Fig2_mechanism_schematic.pdf** (vector graphics)

### What it Shows:
**Panel A - Dark State (TdT Active):**
- CBCR in compact conformation (green)
- TdT active site accessible (red)
- DNA substrate binding and nucleotide addition

**Panel B - Light State (TdT Inactive):**
- CBCR undergoes conformational change (red/orange)
- Allosteric propagation disrupts active site
- No nucleotide addition to DNA

**Arrow between panels:** Shows red/far-red light trigger

### Editable:
The Python script generates a clean schematic. You can:
- Edit colors in the script
- Adjust domain sizes/positions
- Modify labels and annotations
- Export as PDF for Illustrator editing

---

## Figure 3: AlphaFold2 Chimera Model (TdT-CBCR Fusion)

### Option 1: Use ColabFold (Recommended - Free & Easy)

1. **Prepare sequence** with insertion at residue 146:
   ```
   TdT sequence (1-145) + GSGSGS linker + CBCR sequence + GSGSGS linker + TdT sequence (146-end)
   ```

2. **Run ColabFold**:
   - Go to: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb
   - Paste chimeric sequence
   - Run prediction (takes ~30 min)
   - Download best model PDB

3. **Visualize in ChimeraX**:
   ```bash
   chimerax your_alphafold_model.pdb
   ```

   Then run these commands:
   ```
   color :1-145 cornflowerblue
   color :146-296 forestgreen
   color :297-510 wheat
   show :343,345,457 atoms
   style :343,345,457 stick
   color :343,345,457 red
   save Grant_Fig3_chimera_model.png width 3000 height 3000 supersample 3
   ```

### Option 2: Use Existing Script (If AlphaFold Model Available)

If you already have an AlphaFold model:

```bash
chimerax chimera_scripts/grant_figure3_alphafold_chimera.cxc
```

I'll create this script if you provide the AlphaFold model.

### Candidate CBCR Domains for Insertion:

**AnPixJg2** (Recommended):
- ~150 residues
- Red/green photoswitching
- Oxygen-independent
- Well-characterized

**NpR3784**:
- ~160 residues
- Red/far-red switching
- Single GAF domain

**DrBphP-PCM**:
- Larger (~300 residues)
- Use minimal photosensory core module

### Sequence Construction Example:

```
>TdT_AnPixJg2_Res146_Chimera
[TdT 1-145]
GSGSGS
[AnPixJg2 full sequence]
GSGSGS
[TdT 146-end]
```

---

## Assembly into Multi-Panel Figure

### Using Illustrator/Inkscape:

1. Import all PNG files
2. Arrange in grid:
   ```
   Figure 1A  Figure 1B  │  Figure 2
   Figure 1C  Figure 1D  │  (mechanism)
   ─────────────────────┼──────────
   Figure 3              │  Figure 3
   (AlphaFold front)     │  (rotated)
   ```

3. Add panel labels: **A**, **B**, **C**, **D**, **E**, **F**
4. Add scale bars where appropriate
5. Ensure consistent font sizes

### Using Python (Automated Assembly):

I can create a script to automatically assemble all panels if you'd like!

---

## Quick Start: Generate All Figures Now

```bash
cd /Users/jeremylinsley/Documents/protein_modeling
source venv/bin/activate

# Figure 1 (run in background or separate terminal)
chimerax chimera_scripts/grant_figure1_domain_architecture.cxc

# Figure 2 (while ChimeraX is running)
python scripts/generate_mechanism_figure.py

# Figure 3 - Need AlphaFold model first
# Follow ColabFold instructions above
```

---

## Customization

### Change Colors:
Edit the `.cxc` files to modify colors:
- `cornflowerblue` → any color name
- `wheat` → any color name
- RGB: `color :1-130 #4169E1`

### Change Resolution:
In `.cxc` files, modify:
```
save filename.png width 3000 height 3000 supersample 3
```
- Width/Height: pixels (3000 = publication quality)
- Supersample: antialiasing quality (3 = high)

### Add More Labels:
```
label :residue_number text "Your Label" height 2.0 bgColor white
```

---

## Troubleshooting

**ChimeraX not found?**
```bash
alias chimerax='/Applications/ChimeraX.app/Contents/MacOS/ChimeraX'
```

**Python script fails?**
Make sure virtual environment is activated:
```bash
source venv/bin/activate
pip install matplotlib
```

**Need different views?**
Edit the ChimeraX scripts and change:
- `turn y 90` - rotate 90° around Y axis
- `turn x 45` - rotate 45° around X axis
- `zoom 0.5` - zoom out (1.5 = zoom in)

---

## Citation Information

**Structures:**
- TdT: PDB 4I27 (Delarue et al.)
- Include in Methods: "Structural models based on bovine TdT (PDB: 4I27)"

**Software:**
- UCSF ChimeraX (cite: Pettersen et al., 2021)
- AlphaFold2 (cite: Jumper et al., 2021)
- BioPython (cite: Cock et al., 2009)

---

## Need Help?

- Adjust colors/labels: Edit the `.cxc` scripts
- Generate additional views: Modify rotation commands
- AlphaFold modeling: See ColabFold link above
- Assembly/layout: Use Illustrator or I can create Python script

Ready to generate your grant figures! 🎨
