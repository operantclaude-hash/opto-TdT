# Troubleshooting Low pLDDT Scores in ColabFold

You got pLDDT < 50 across the whole protein. This is NOT normal for a TdT chimera!

## Most Likely Cause: Sequence Format Error

### Check #1: Did you include the header line?

**WRONG** ❌:
```python
query_sequence = '>TdT_AnPixJg2_Res146_GS6
AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPI...'
```

**CORRECT** ✓:
```python
query_sequence = 'AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPI...'
```

The `>` header line is ONLY for FASTA files. ColabFold wants JUST the amino acid sequence!

### Check #2: Are there line breaks in the middle?

**WRONG** ❌:
```python
query_sequence = 'AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPI
TSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEK'
```

**CORRECT** ✓:
```python
query_sequence = 'AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPITSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEK...'
```

OR use triple quotes:
```python
query_sequence = '''AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPI
TSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEK'''
```

---

## Second Most Likely: MSA Search Failed

### Check the Output Logs

Look for lines like:
```
Searching against databases...
Found X sequences for your protein
```

**If X < 100**: The MSA search failed or found very few homologs.

### Fix: Use Better MSA Mode

Find this setting (might be in "Advanced Settings"):
```python
msa_mode = "MMseqs2_uniref_env"
```

Try these in order:
1. `msa_mode = "mmseqs2_uniref"`
2. `msa_mode = "single_sequence"` (no MSA, just use structure)

---

## Fix: Use Template Mode (RECOMMENDED!)

Since TdT has a crystal structure, tell ColabFold to use it!

Find:
```python
template_mode = "none"
```

Change to:
```python
template_mode = "pdb70"
```

This will find crystal structure 4I27 and use it as a template for the TdT parts.

**Expected result**: TdT parts should score >80 pLDDT, CBCR should score 70-90, linkers 50-70.

---

## Test: Run Just TdT First

To verify ColabFold is working, try predicting JUST the TdT sequence (no CBCR):

### TdT-Only Sequence (361 residues):
```
AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPITSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEKWFRMGFRTLSKIQSDKSLRFTQMQKAGFLYYEDLVSCVNRPEAEAVSMLVKEAVVTFLPDALVTMTGGFRRGKMTGHDVDFLITSPEATEDEEQQLLHKVTDFWKQQGLLLYCDILESTFEKFKQPSALDHFQKCFLILKLDHGRVHSEKSGQQEGKGWKAIRVDLVMCPYDRRAFALLGWTGSRQFERDLRRYATHERKMMLDNHALYDRTKRVFLEAESEEEIFAHLGLDYIEPWERNA
```

**Expected pLDDT**: >85 across the whole protein (it's from a crystal structure!)

**If this ALSO scores <50**: There's a problem with your ColabFold setup or Google Colab GPU.

---

## Recommended Settings for Your Chimera

When you run the chimera again, use these settings:

```python
query_sequence = 'AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPITSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEKWFRMGFRTLSKIQSDKSLRFTQMQKGSGSGSMTDLQQLLNPQTPGKLKVVDVNDRQVIGNSVIDPKNGQHGLISSNQIGAGFVISNQLADVRGYAVSFDVDQGQNLTVKKRGFVYCDPQGQLTDMGAVDIFAKRYGPSVTTKGAIQLAVGDPEKFSVSLVGQGSTRKPEQVKHFLGIKPGKGSGSGSAGFLYYEDLVSCVNRPEAEAVSMLVKEAVVTFLPDALVTMTGGFRRGKMTGHDVDFLITSPEATEDEEQQLLHKVTDFWKQQGLLLYCDILESTFEKFKQPSALDHFQKCFLILKLDHGRVHSEKSGQQEGKGWKAIRVDLVMCPYDRRAFALLGWTGSRQFERDLRRYATHERKMMLDNHALYDRTKRVFLEAESEEEIFAHLGLDYIEPWERNA'

jobname = 'TdT_CBCR_v2'

# Important settings (if visible):
template_mode = "pdb70"  # Use PDB templates - IMPORTANT!
msa_mode = "mmseqs2_uniref"  # Good MSA coverage
num_models = 5  # Generate 5 models
num_recycles = 6  # More recycles = better quality
use_amber = True  # Refine with AMBER
```

---

## Expected Results for Chimera

With correct settings, you should see:

**pLDDT scores:**
- **TdT N-terminal (1-145)**: 75-90 (has template!)
- **Linker 1 (146-151)**: 50-70 (flexible, this is normal)
- **CBCR domain (152-301)**: 70-85 (well-characterized domain)
- **Linker 2 (302-307)**: 50-70 (flexible, this is normal)
- **TdT C-terminal (308-523)**: 75-90 (has template!)

**Interface region (145-155, 295-310)**: 60-75 (new interaction, some uncertainty OK)

**Overall average**: Should be >70

---

## If Still Getting Low Scores

### Option 1: Try Different Linker

Maybe linkers are too short. Generate with longer linkers:

```bash
cd /Users/jeremylinsley/Documents/protein_modeling
source venv/bin/activate
python scripts/construct_chimeric_sequence.py --cbcr AnPixJg2 --linker GS10
```

This creates a sequence with 10-residue linkers (more flexible).

### Option 2: Try Different CBCR

Maybe AnPixJg2 is incompatible. Try a different one:

```bash
python scripts/construct_chimeric_sequence.py --cbcr NpR3784
```

### Option 3: Try Different Insertion Site

Residue 146 might be problematic. Try site 147:

```bash
python scripts/construct_chimeric_sequence.py --insertion-site 147
```

### Option 4: Use LocalColabFold

The Colab version might have GPU issues. Try the command-line version:
```bash
# Install locally (requires conda)
conda install -c conda-forge -c bioconda colabfold
```

Or use the web server: https://colabfold.mmseqs.com/

---

## Debug Checklist

Before running again, verify:

- [ ] Sequence has NO `>` header line
- [ ] Sequence is one continuous string (or uses triple quotes)
- [ ] `template_mode = "pdb70"` is set
- [ ] `msa_mode` is NOT set to "single_sequence" for first try
- [ ] Sequence length is 523 residues (not 524 or 522)
- [ ] No special characters in sequence (only A-Z amino acids)

---

## Quick Fix Summary

**Most likely fix:**
1. Remove the `>TdT_AnPixJg2_Res146_GS6` header line
2. Make sequence one continuous string
3. Set `template_mode = "pdb70"`
4. Run again

**Expected time**: Still ~30 min, but should get pLDDT >70 this time!

---

## Need More Help?

Can you share:
1. Exact sequence you pasted (first 100 characters)
2. Screenshot of the pLDDT plot (the colored bar)
3. Any error messages from the logs

Then I can diagnose the exact issue!
