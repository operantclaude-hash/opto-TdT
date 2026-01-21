# Installing ChimeraX for TdT Visualization

## Quick Install Guide

### Step 1: Download ChimeraX
1. Go to: https://www.cgl.ucsf.edu/chimerax/download.html
2. Click "Download ChimeraX 1.8" (or latest version)
3. Select **macOS** version
4. Download the `.dmg` file

### Step 2: Install
1. Open the downloaded `.dmg` file
2. Drag ChimeraX to your Applications folder
3. Open ChimeraX from Applications (you may need to allow it in System Preferences > Security)

### Step 3: Run Your Visualization Scripts

Once installed, you can run the ChimeraX scripts from terminal:

```bash
# Navigate to your project directory
cd /Users/jeremylinsley/Documents/protein_modeling

# Run the basic visualization
/Applications/ChimeraX.app/Contents/MacOS/ChimeraX chimera_scripts/tdt_basic_visualization.cxc

# Or run the publication figures script
/Applications/ChimeraX.app/Contents/MacOS/ChimeraX chimera_scripts/tdt_publication_figures.cxc
```

Or simply:
1. Open ChimeraX application
2. Go to File > Open
3. Navigate to `protein_modeling/chimera_scripts/`
4. Open `tdt_basic_visualization.cxc` or `tdt_publication_figures.cxc`

### Step 4: Create Alias (Optional)

To make it easier to run from terminal, add this to your `~/.zshrc`:

```bash
alias chimerax='/Applications/ChimeraX.app/Contents/MacOS/ChimeraX'
```

Then you can simply run:
```bash
chimerax chimera_scripts/tdt_basic_visualization.cxc
```

## What the Scripts Will Do

- **tdt_basic_visualization.cxc**: Loads TdT structure with active site highlighted
- **tdt_publication_figures.cxc**: Generates 6 publication-quality figures automatically
- **4I27_visualization.cxc**: Custom script highlighting your top 5 insertion sites

## Alternative: Use Python Visualization

If you prefer not to install ChimeraX right now, we also have Python-based visualization
that works in Jupyter notebooks or can generate static images.
