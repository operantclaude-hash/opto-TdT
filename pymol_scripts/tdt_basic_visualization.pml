# PyMOL Basic TdT Visualization Script
# Usage: pymol tdt_basic_visualization.pml
# Or within PyMOL: @tdt_basic_visualization.pml

# Load structure (modify path as needed)
load ../structures/4I27.pdb, tdt

# Basic setup
bg_color white
set ray_opaque_background, on
set antialias, 2
set ray_trace_mode, 1
set cartoon_fancy_helices, 1
set cartoon_smooth_loops, 1

# Overall structure view
hide everything
show cartoon, tdt

# Color by secondary structure
color skyblue, tdt and ss h      # Helices - blue
color salmon, tdt and ss s       # Sheets - salmon
color wheat, tdt and ss l+''     # Loops - wheat

# Highlight catalytic triad (D343, D345, E457)
select catalytic, tdt and resi 343+345+457
show sticks, catalytic
color red, catalytic and not name c+n+o
color tv_red, catalytic and name c+n+o
set stick_radius, 0.2, catalytic
label catalytic and name ca, "%s-%s" % (resn, resi)
set label_size, 20
set label_color, red

# Highlight metal binding residues (D343, D345, D434)
select metal_binding, tdt and resi 343+345+434
show sticks, metal_binding
color orange, metal_binding and not name c+n+o

# Show any metal ions
select metals, tdt and (resn MG or resn CA or resn MN or resn ZN or resn FE)
show spheres, metals
color magenta, metals
set sphere_scale, 0.6, metals

# Show DNA if present
select dna, tdt and (resn DA or resn DT or resn DG or resn DC or resn A or resn T or resn G or resn C)
show sticks, dna
color cyan, dna
set stick_radius, 0.15, dna

# Overall view
zoom tdt
orient tdt

# Clean up selections
deselect

print "Basic TdT visualization loaded."
print "Active site residues highlighted in red."
print "Use 'ray' command to render high-quality image."
print "Example: ray 2400, 2400; png tdt_overall.png, dpi=300"
