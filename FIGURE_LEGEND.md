# Figure Legends for Grant Proposal

## Figure: TdT Structure with Optogenetic Insertion Sites

### To Generate:
```bash
cd /Users/jeremylinsley/Documents/protein_modeling
chimerax chimera_scripts/grant_figure_clean.cxc
```

### Output Files (6 total):
1. `Grant_Clean_Front.png` - Front view
2. `Grant_Clean_Angle.png` - 45° angle view (best for depth)
3. `Grant_Clean_Side.png` - Side view
4. `Grant_Clean_Top.png` - Top view (ring architecture)
5. `Grant_Clean_Sites_Closeup.png` - Zoom on insertion sites
6. `Grant_Clean_Bfactor.png` - Flexibility colored version

---

## Color Scheme

### Domain Architecture (Figures 1-5):

| Domain | Color | Hex | Residues |
|--------|-------|-----|----------|
| **Index Finger** | Deep Blue | #2E86AB | 149-243 |
| **Fingers** | Teal | #06A77D | 243-302 |
| **Palm** | Warm Gray | #A4A9AD | 303-451 |
| **Thumb** | Coral | #F24236 | 452-510 |

### Functional Elements:

| Element | Style | Color | Hex |
|---------|-------|-------|-----|
| **Active Site** (D343, D345, E457) | Sticks | Bright Red | #D62828 |
| **Brooch** (141-145) | Small Spheres | Magenta | #D81159 |

### Insertion Sites (Priority 1-3):

| Site | Residues | Color | Hex | Size | Mechanism |
|------|----------|-------|-----|------|-----------|
| **#1** | 146-147 | Electric Green | #06FFA5 | 2.5 Å | Ring destabilization (brooch) |
| **#2** | 281 | Lime | #AAFF00 | 2.0 Å | Fingers rigidification |
| **#3** | 230-231 | Yellow | #FFE548 | 1.8 Å | Domain interface disruption |

### B-factor Coloring (Figure 6):

| Flexibility | Color | B-factor Range |
|-------------|-------|----------------|
| **Rigid** | Blue | 20-35 |
| **Moderate** | White | 35-50 |
| **Flexible** | Yellow | 50-65 |
| **Highly Flexible** | Red | 65+ |

---

## Recommended Figure Legends

### For Grant Proposal:

**Figure X: Structure-guided design of optogenetic TdT insertion sites.**

*Crystal structure of bovine Terminal deoxynucleotidyl Transferase (TdT, PDB: 4I27) showing domain architecture and proposed CBCR insertion sites. TdT consists of four subdomains arranged in a ring architecture: index finger (deep blue), fingers (teal), palm (gray), and thumb (coral). The catalytic triad (D343, D345, E457) is shown as red sticks. Three top-priority insertion sites are highlighted: Site 1 (residues 146-147, electric green spheres) targets the post-brooch region adjacent to the critical index-thumb coupling interface (brooch shown as magenta spheres, residues 141-145); Site 2 (residue 281, lime sphere) targets the fingers subdomain with known allosteric connectivity; Site 3 (residues 230-231, yellow spheres) targets the index-fingers domain boundary. Insertion sites were selected based on high flexibility, safe distance from the active site (>20 Å), and mechanistic coupling to catalytic function.*

---

**Figure X-alt: B-factor analysis identifies flexible regions for domain insertion.**

*Same structure as Figure X, colored by B-factor (temperature factor) to indicate structural flexibility. Blue regions (B-factor 20-35) represent rigid structural cores essential for catalysis. Yellow-to-red regions (B-factor >50) indicate flexible loops and domain interfaces suitable for CBCR insertion. The top three insertion sites (Site 1: electric green, Site 2: lime, Site 3: yellow) were selected for their high flexibility (yellow-red underlying color), mechanistic coupling to active site function, and spatial accessibility. The active site (red sticks) remains in a rigid environment (blue), ensuring catalytic competence is preserved in the dark state.*

---

## Tips for Publication

### Best Figure for Grant:
**Use `Grant_Clean_Angle.png`** (45° rotation)
- Shows depth and 3D structure
- All domains visible
- Top 3 sites clearly separated spatially
- Professional modern color scheme

### Alternative Options:

1. **For emphasizing flexibility:** Use `Grant_Clean_Bfactor.png`
   - Shows why sites were selected (high B-factor)
   - Validates computational analysis

2. **For showing ring architecture:** Use `Grant_Clean_Top.png`
   - Shows doughnut-shaped structure
   - Illustrates central dNTP access channel

3. **For mechanistic detail:** Use `Grant_Clean_Sites_Closeup.png`
   - Zoom on Site 1 and brooch
   - Shows spatial relationship

---

## Multi-Panel Figure Option

### Recommended Layout:

```
┌─────────────┬─────────────┐
│             │             │
│   Panel A   │   Panel B   │
│  (Angle)    │  (Closeup)  │
│             │             │
├─────────────┴─────────────┤
│                           │
│        Panel C            │
│     (B-factor colored)    │
│                           │
└───────────────────────────┘
```

**Panel A:** Overall structure with domains and top 3 sites (Angle view)
**Panel B:** Zoom on Site 1 showing brooch region (Closeup view)
**Panel C:** B-factor colored version showing flexibility rationale

### Legend for Multi-Panel:

**Figure X: Structure-guided optogenetic engineering of TdT.**

*(A) Crystal structure of bovine TdT (PDB: 4I27) showing domain architecture (index finger: deep blue, fingers: teal, palm: gray, thumb: coral) and three top-priority CBCR insertion sites (Site 1: electric green, Site 2: lime, Site 3: yellow). Active site catalytic residues shown as red sticks. (B) Close-up of Site 1 (residues 146-147) adjacent to the brooch motif (magenta spheres, residues 141-145), which mediates critical index finger-thumb coupling for ring architecture maintenance. (C) B-factor colored structure (blue: rigid, yellow-red: flexible) showing that insertion sites coincide with flexible regions while preserving rigid catalytic core. Sites were selected for high flexibility (B-factor >60), mechanistic coupling to catalysis, and safe distance from active site (>20 Å).*

---

## Color Palette Hex Codes (for Illustrator/Photoshop)

Copy-paste ready:

**Domains:**
- Index Finger: `#2E86AB`
- Fingers: `#06A77D`
- Palm: `#A4A9AD`
- Thumb: `#F24236`

**Functional:**
- Active Site: `#D62828`
- Brooch: `#D81159`

**Sites:**
- Site 1 (Best): `#06FFA5`
- Site 2: `#AAFF00`
- Site 3: `#FFE548`

**B-factor:**
- Rigid (Blue): `#0000FF` → White: `#FFFFFF` → Flexible (Yellow): `#FFFF00` → Very Flexible (Red): `#FF0000`

---

## Resolution and Format

All figures generated at:
- **Resolution:** 3000 × 3000 pixels
- **DPI:** 300 (when printed at 10" × 10")
- **Format:** PNG (lossless)
- **Background:** White (publication-ready)
- **Anti-aliasing:** 3× supersampling (smooth edges)

Perfect for:
- NIH grant applications
- Journal submissions (Nature, Science, Cell format)
- Presentations (scales down beautifully)
- Posters (high resolution)

---

## If You Need to Edit Colors in ChimeraX

Open the script and modify these lines:

```python
# Change index finger color from deep blue to purple:
color :149-243 #9D4EDD

# Change Site 1 from electric green to hot pink:
color :146,147 #FF006E

# Make active site brighter:
color :343,345,457 #FF0000
```

Hex color picker: https://htmlcolorcodes.com/

---

## Summary

✓ **6 clean figures** - No clutter, no labels
✓ **Modern color palette** - Snappy and professional
✓ **Publication-ready** - 300 DPI, white background
✓ **Flexible usage** - Use individually or combine into multi-panel

**Best for grant:** `Grant_Clean_Angle.png` + legend text above
