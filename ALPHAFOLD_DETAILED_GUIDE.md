# AlphaFold2 / ColabFold Detailed Guide

Complete step-by-step instructions for predicting your TdT-CBCR chimera structure.

## Step 1: Open ColabFold

Go to: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb

**Note**: You'll need a Google account. It's free to use!

---

## Step 2: Input Your Sequence

Find the cell labeled **"query_sequence"** (usually the first input cell)

Paste this EXACTLY (including the >header line):

```
>TdT_AnPixJg2_Res146_GS6
AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPITSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEKWFRMGFRTLSKIQSDKSLRFTQMQKGSGSGSMTDLQQLLNPQTPGKLKVVDVNDRQVIGNSVIDPKNGQHGLISSNQIGAGFVISNQLADVRGYAVSFDVDQGQNLTVKKRGFVYCDPQGQLTDMGAVDIFAKRYGPSVTTKGAIQLAVGDPEKFSVSLVGQGSTRKPEQVKHFLGIKPGKGSGSGSAGFLYYEDLVSCVNRPEAEAVSMLVKEAVVTFLPDALVTMTGGFRRGKMTGHDVDFLITSPEATEDEEQQLLHKVTDFWKQQGLLLYCDILESTFEKFKQPSALDHFQKCFLILKLDHGRVHSEKSGQQEGKGWKAIRVDLVMCPYDRRAFALLGWTGSRQFERDLRRYATHERKMMLDNHALYDRTKRVFLEAESEEEIFAHLGLDYIEPWERNA
```

---

## Step 3: Configure Settings (IMPORTANT!)

Scroll down and look for the settings section. Here's what to change:

### Essential Settings:

**1. `jobname`** (optional but recommended)
```python
jobname = "TdT_AnPixJg2_Res146"
```
This names your output files clearly.

**2. `num_models`**
```python
num_models = 5
```
**KEEP AS 5** - This generates 5 models and picks the best one. Default is correct.

**3. `use_amber`**
```python
use_amber = True
```
**SET TO TRUE** - This refines the structure. IMPORTANT for accuracy!

**4. `template_mode`**
```python
template_mode = "none"
```
**KEEP AS "none"** - For chimeric proteins, templates can confuse the prediction.

**5. `num_recycles`**
```python
num_recycles = 3
```
**KEEP AS 3** - Good balance of speed vs. accuracy. You can increase to 6 for higher confidence but it takes longer.

### Advanced Settings (Usually Keep Default):

**6. `model_type`**
```python
model_type = "auto"
```
**KEEP AS "auto"** - Let ColabFold choose the best model type.

**7. `num_relax`**
```python
num_relax = 0
```
**KEEP AS 0** if `use_amber = True`. This is redundant with AMBER relaxation.

**8. `msa_mode`**
```python
msa_mode = "mmseqs2_uniref_env"
```
**KEEP DEFAULT** - This searches for related sequences to improve prediction.

**9. `pair_mode`**
```python
pair_mode = "unpaired_paired"
```
**KEEP DEFAULT** - For single chains this is fine.

**10. `use_dropout`**
```python
use_dropout = False
```
**KEEP AS False** - For your first run, keep this off. It adds randomness for ensemble predictions.

---

## Step 4: Run the Prediction

### Option A: Run All Cells (Recommended)

At the top menu:
```
Runtime → Run all
```

This will:
1. Install dependencies (~2 minutes)
2. Download database files (~3 minutes, only first time)
3. Generate MSA (multiple sequence alignment) (~5 minutes)
4. Run AlphaFold prediction (~15-20 minutes for 5 models)
5. Relax with AMBER (~5 minutes)

**Total time: ~25-30 minutes**

### Option B: Run Cell-by-Cell

Click the play button ▶️ on each cell in order. Wait for each to finish before the next.

---

## Step 5: Monitor Progress

You'll see progress bars and output like:

```
Running model_1_ptm
Running model_2_ptm
Running model_3_ptm
Running model_4_ptm
Running model_5_ptm
```

Then:
```
Relaxing rank_001...
Relaxing rank_002...
```

**Don't worry if it seems slow!** This is normal.

---

## Step 6: Download Your Results

When complete, you'll see a file browser on the left side with these files:

### Files to Download:

**MOST IMPORTANT:**
- **`rank_001_model_X_ptm_relaxed.pdb`** - Best model (highest confidence)
  - This is what you want for your grant figure!

**Also useful:**
- **`rank_001_model_X_ptm_unrelaxed.pdb`** - Same model before AMBER relaxation
- **`TdT_AnPixJg2_Res146_coverage.png`** - Shows sequence coverage
- **`TdT_AnPixJg2_Res146_plddt.png`** - Shows prediction confidence
- **`TdT_AnPixJg2_Res146_pae.png`** - Shows domain interactions
- **`log.txt`** - Full prediction log

### How to Download:

1. Click the folder icon 📁 on the left sidebar
2. Find the file
3. Right-click → Download

**Download at minimum:**
- rank_001_*_relaxed.pdb (the best model)
- The .png confidence plots

---

## Step 7: Interpret the Results

### Understanding pLDDT (Confidence Score)

The model has a per-residue confidence score (pLDDT):

- **> 90**: Very high confidence (dark blue in plots)
- **70-90**: Good confidence (light blue)
- **50-70**: Low confidence (yellow) - flexible regions
- **< 50**: Very low confidence (orange/red) - likely disordered

**What to expect for your chimera:**
- TdT domains: Should be 70-90+ (well-characterized protein)
- CBCR domain: Should be 70-90+ (also well-characterized)
- Linkers (GSGSGS): Will be 50-70 (flexible, this is normal!)
- Interface region: 60-80 (new interaction, some uncertainty is OK)

### Understanding PAE (Predicted Aligned Error)

The PAE plot shows how well different parts interact:

- **Dark blue**: Domains are well-positioned relative to each other
- **Light blue/green**: Some uncertainty in relative position
- **Yellow/red**: High uncertainty (domains might move independently)

**What to expect:**
- Diagonal (each domain with itself): Should be dark blue
- Off-diagonal (TdT vs CBCR): Might be lighter - this is OK! Means domains are independent.

---

## Step 8: Visualize in ChimeraX

### Quick View (Just to Check):

```bash
chimerax /path/to/rank_001_*_relaxed.pdb
```

Then in ChimeraX:
```
color bfactor palette blue:yellow:red
```

This colors by confidence:
- Blue = high confidence
- Yellow = medium
- Red = low confidence

### Generate Grant Figure 3:

1. **Edit the script** I made:
   Open: `chimera_scripts/grant_figure3_alphafold_chimera.cxc`

2. **Uncomment and update line 13:**
   ```
   open /path/to/your/rank_001_model_X_ptm_relaxed.pdb
   ```

3. **Run it:**
   ```bash
   chimerax chimera_scripts/grant_figure3_alphafold_chimera.cxc
   ```

This will automatically generate all Figure 3 panels!

---

## Troubleshooting

### "Out of Memory" Error

**Solution**: Reduce `num_models` to 3 instead of 5
```python
num_models = 3
```

### Takes Too Long (>1 hour)

**Solution**: Your sequence might be using a slow GPU. Try:
```
Runtime → Disconnect and delete runtime
```
Then start over. You might get assigned a better GPU.

### "MSA generation failed"

**Solution**: Internet connectivity issue. Try:
```
Runtime → Restart runtime
```

### Low Confidence Predictions (pLDDT < 70)

**Possible causes:**
1. **Linker too short** - Try generating with `--linker GS8` or `GS10`
2. **Unusual chimera** - Some domain combinations are hard to predict
3. **Run with more recycles**:
   ```python
   num_recycles = 6
   ```

### Want Multiple Linker Variants?

Run my script again with different linkers:

```bash
# Generate with longer linker
python scripts/construct_chimeric_sequence.py --cbcr AnPixJg2 --linker GS10

# Generate with rigid linker
python scripts/construct_chimeric_sequence.py --cbcr AnPixJg2 --linker rigid

# Try different CBCR domain
python scripts/construct_chimeric_sequence.py --cbcr NpR3784
```

Then run each through ColabFold and compare results!

---

## Quick Settings Checklist

Before clicking "Run all", verify:

- ✓ Sequence pasted (including >header line)
- ✓ `jobname = "TdT_AnPixJg2_Res146"` (or similar)
- ✓ `num_models = 5`
- ✓ `use_amber = True` ← **IMPORTANT!**
- ✓ `template_mode = "none"`
- ✓ `num_recycles = 3` (or 6 for higher quality)
- ✓ Everything else at default

Then: **Runtime → Run all**

---

## Expected Timeline

| Step | Time | What's Happening |
|------|------|------------------|
| Install packages | 2 min | Setting up environment |
| Download databases | 3 min | First time only |
| MSA generation | 5 min | Finding related sequences |
| Model 1 prediction | 4 min | Running AlphaFold |
| Model 2-5 prediction | 16 min | 4 more models |
| AMBER relaxation | 5 min | Energy minimization |
| **Total** | **~30 min** | Grab coffee! ☕ |

---

## What You'll Get

**Best model**: `rank_001_model_X_ptm_relaxed.pdb`

This contains:
- 523 atoms (one per residue)
- B-factor column = pLDDT confidence score
- 3D coordinates of your chimera
- Ready for visualization!

**Use this for:**
- Grant Figure 3
- Understanding domain arrangement
- Planning mutagenesis experiments
- Molecular dynamics starting structure

---

## Next Steps After Prediction

1. **Download rank_001 model**
2. **Check confidence plots** - Are scores >70?
3. **Visualize in ChimeraX** - Does it look reasonable?
4. **Generate Figure 3** - Run the grant_figure3 script
5. **Validate design** - Does CBCR-TdT interface make sense?

---

## Questions?

- Low confidence? Try longer linker or different CBCR
- Weird structure? Check if domains clash - might need different insertion site
- Need help? Share the pLDDT and PAE plots - I can interpret them!

Good luck! The prediction should work well for this chimera. 🎯
