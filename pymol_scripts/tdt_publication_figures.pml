# PyMOL Publication-Quality Figure Generation Script
# Generates multiple views for grant figures
# Usage: pymol -c tdt_publication_figures.pml (command-line mode)
# Or: pymol tdt_publication_figures.pml (GUI mode)

# Configuration
set ray_opaque_background, on
set antialias, 2
set ray_trace_mode, 1
set ray_shadows, 1
set depth_cue, 0
set specular, 0.2
set ambient, 0.4
set cartoon_fancy_helices, 1
set cartoon_smooth_loops, 1
set cartoon_side_chain_helper, on

# Load structure
load ../structures/4I27.pdb, tdt
bg_color white

# =============================================================================
# Figure 1: Overall Structure with Domain Coloring
# =============================================================================
print "Generating Figure 1: Overall structure..."

hide everything
show cartoon, tdt

# Color by domain (you may need to adjust residue ranges based on TdT structure)
# BRCT domain: approximately residues 1-130
# Catalytic core: approximately residues 131-510
# Adjust these ranges based on actual TdT structure

color palegreen, tdt and resi 1-130        # BRCT domain
color skyblue, tdt and resi 131-510        # Catalytic core

# Highlight active site
select active_site, tdt and resi 343+345+457
show sticks, active_site
color red, active_site
set stick_radius, 0.2, active_site

# Metal ions
select metals, tdt and (resn MG or resn CA or resn MN or resn ZN)
show spheres, metals
color magenta, metals
set sphere_scale, 0.5, metals

zoom tdt
orient tdt
ray 2400, 2400
png ../outputs/figures/Fig1_TdT_overall.png, dpi=300

# =============================================================================
# Figure 2: Active Site Close-up
# =============================================================================
print "Generating Figure 2: Active site..."

hide everything
show cartoon, tdt
color grey70, tdt

# Show active site residues as sticks
select active_site, tdt and resi 343+345+434+457
show sticks, active_site
color atomic, active_site
util.cbag active_site

# Show nearby residues
select nearby, tdt within 5 of active_site
show lines, nearby and not active_site
color grey50, nearby and not active_site

# Metal ions
show spheres, metals
color magenta, metals

# Add labels
label active_site and name ca, "%s%s" % (resn, resi)
set label_size, 18
set label_color, black

zoom active_site, 8
ray 2400, 2400
png ../outputs/figures/Fig2_active_site.png, dpi=300

# =============================================================================
# Figure 3: Surface Representation with Active Site
# =============================================================================
print "Generating Figure 3: Surface representation..."

hide everything
show surface, tdt
set transparency, 0.2
color white, tdt

# Color active site on surface
color red, active_site
set transparency, 0, active_site

zoom tdt
orient tdt
ray 2400, 2400
png ../outputs/figures/Fig3_surface.png, dpi=300

# =============================================================================
# Figure 4: Loop Regions (Candidate Insertion Sites)
# =============================================================================
print "Generating Figure 4: Loop regions..."

hide everything
show cartoon, tdt
color grey80, tdt

# Highlight loop regions (adjust based on actual structure)
# Loop1 region: approximately 380-400
select loop1, tdt and resi 380-400
color green, loop1
set cartoon_loop_radius, 0.3, loop1

# Show as spheres to emphasize
show spheres, loop1 and name ca
set sphere_scale, 0.3, loop1
set sphere_transparency, 0.5, loop1

# Active site for reference
color red, active_site
show sticks, active_site
set stick_radius, 0.15, active_site

zoom tdt
orient tdt
ray 2400, 2400
png ../outputs/figures/Fig4_loop_regions.png, dpi=300

# =============================================================================
# Figure 5: B-factor (Flexibility) Coloring
# =============================================================================
print "Generating Figure 5: B-factor coloring..."

hide everything
show cartoon, tdt

# Color by B-factor (blue=low/rigid, red=high/flexible)
spectrum b, blue_white_red, tdt, minimum=10, maximum=50
set cartoon_putty, on
set cartoon_putty_scale_min, 0.8
set cartoon_putty_scale_max, 2.0
set cartoon_putty_transform, 1

# Active site
show sticks, active_site
color yellow, active_site

zoom tdt
orient tdt
ray 2400, 2400
png ../outputs/figures/Fig5_bfactor.png, dpi=300

# =============================================================================
# Figure 6: Electrostatic Surface (if APBS is available)
# =============================================================================
# Note: This requires APBS plugin. Uncomment if available.
# print "Generating Figure 6: Electrostatic surface..."
# plugin apbs
# apbs prepare
# apbs run
# hide everything
# show surface, tdt
# ramp_new e_lvl, tdt, [-10,0,10]
# set surface_color, e_lvl, tdt
# zoom tdt
# ray 2400, 2400
# png ../outputs/figures/Fig6_electrostatics.png, dpi=300

# =============================================================================
# Clean up and finish
# =============================================================================
deselect
set cartoon_putty, off

print ""
print "============================================================"
print "Figure generation complete!"
print "Figures saved to ../outputs/figures/"
print ""
print "Generated figures:"
print "  Fig1_TdT_overall.png - Overall structure"
print "  Fig2_active_site.png - Active site close-up"
print "  Fig3_surface.png - Surface representation"
print "  Fig4_loop_regions.png - Loop regions for insertion"
print "  Fig5_bfactor.png - Flexibility (B-factor)"
print "============================================================"
