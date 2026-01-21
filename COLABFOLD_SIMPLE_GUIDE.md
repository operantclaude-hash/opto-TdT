# ColabFold Simple Guide - What You Actually See

## What You'll Actually See in ColabFold

When you open https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb

You'll see **code cells** (not a form). Here's what to do:

---

## Step 1: Find the First Code Cell

Look for a cell that starts with something like:

```python
query_sequence = 'SEQUENCE'
```

or

```python
#@title Input protein sequence(s)
query_sequence = 'PIAQIHILEGRSDEQKETLIREVSEAISRSLDAPLTSVRVIITEMAKGHFGIGGELASK'
```

---

## Step 2: Replace the Sequence

**Delete** the example sequence and paste yours:

```python
query_sequence = 'AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPITSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEKWFRMGFRTLSKIQSDKSLRFTQMQKGSGSGSMTDLQQLLNPQTPGKLKVVDVNDRQVIGNSVIDPKNGQHGLISSNQIGAGFVISNQLADVRGYAVSFDVDQGQNLTVKKRGFVYCDPQGQLTDMGAVDIFAKRYGPSVTTKGAIQLAVGDPEKFSVSLVGQGSTRKPEQVKHFLGIKPGKGSGSGSAGFLYYEDLVSCVNRPEAEAVSMLVKEAVVTFLPDALVTMTGGFRRGKMTGHDVDFLITSPEATEDEEQQLLHKVTDFWKQQGLLLYCDILESTFEKFKQPSALDHFQKCFLILKLDHGRVHSEKSGQQEGKGWKAIRVDLVMCPYDRRAFALLGWTGSRQFERDLRRYATHERKMMLDNHALYDRTKRVFLEAESEEEIFAHLGLDYIEPWERNA'
```

**IMPORTANT**: Keep it as one long line in the quotes, or use triple quotes:

```python
query_sequence = '''AVKKISQYACQRRTTLNNYNQLFTDALDILAENDELRENEGSCLAFMRASSVLKSLPFPI
TSMKDTEGIPCLGDKVKSIIEGIIEDGESSEAKAVLNDERYKSFKLFTSVFGVGLKTAEK
WFRMGFRTLSKIQSDKSLRFTQMQKGSGSGSMTDLQQLLNPQTPGKLKVVDVNDRQVIGN
SVIDPKNGQHGLISSNQIGAGFVISNQLADVRGYAVSFDVDQGQNLTVKKRGFVYCDPQG
QLTDMGAVDIFAKRYGPSVTTKGAIQLAVGDPEKFSVSLVGQGSTRKPEQVKHFLGIKPG
KGSGSGSAGFLYYEDLVSCVNRPEAEAVSMLVKEAVVTFLPDALVTMTGGFRRGKMTGHD
VDFLITSPEATEDEEQQLLHKVTDFWKQQGLLLYCDILESTFEKFKQPSALDHFQKCFLI
LKLDHGRVHSEKSGQQEGKGWKAIRVDLVMCPYDRRAFALLGWTGSRQFERDLRRYATHE
RKMMLDNHALYDRTKRVFLEAESEEEIFAHLGLDYIEPWERNA'''
```

---

## Step 3: Look for a "jobname" Field (Optional)

You might see:

```python
jobname = 'test'
```

Change it to:

```python
jobname = 'TdT_AnPixJg2_Res146'
```

This is optional but helps you identify your files later.

---

## Step 4: Check for Settings (May or May Not Be Visible)

**Modern ColabFold** often hides settings and uses good defaults. You might see these variables in a cell:

If you see them, here's what to check:

```python
use_amber = False  # Change this to True if you see it
num_models = 5     # Keep as is
template_mode = "none"  # Keep as is
num_recycles = 3   # Keep as is (or change to 6 for better quality)
```

**If you DON'T see these settings**, that's fine! The defaults are usually good.

---

## Step 5: Run Everything

**Two options:**

### Option A (Easiest):
At the top menu: `Runtime` → `Run all`

### Option B:
Click the ▶️ play button on each cell going from top to bottom.

---

## What Actually Happens

You'll see output like:

```
Installing ColabFold...
Downloading databases...
Searching against MSA databases...
Running AlphaFold...
Model 1 - done
Model 2 - done
Model 3 - done
Model 4 - done
Model 5 - done
```

**Time**: 20-40 minutes depending on Google's GPU assignment

---

## Download Your Results

When done, look at the **Files** panel on the left (📁 icon).

You'll see files like:
- `test_relaxed_rank_001_*.pdb` ← **Download this one!**
- `test_unrelaxed_rank_001_*.pdb`
- `test_scores_rank_001_*.json`
- `test_pae.png` - Prediction confidence plot
- `test_plddt.png` - Per-residue confidence

**Download the `*_relaxed_rank_001_*.pdb` file** - that's your best model!

---

## Can't Find Settings?

**That's OK!** Modern ColabFold uses smart defaults:

- ✓ It automatically uses multiple models
- ✓ It automatically does AMBER relaxation (usually)
- ✓ It automatically picks the best templates
- ✓ It automatically optimizes for your sequence

**Just paste your sequence and click Run all!**

---

## Alternative: Use the Simpler Interface

If the notebook is confusing, try the **web server** instead:

**Go to**: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/beta/AlphaFold2_advanced.ipynb

This has a cleaner interface with dropdown menus instead of code.

---

## Even Simpler: LocalColabFold Web Server

Try: https://colabfold.mmseqs.com/

This is a web form (no coding required):
1. Paste sequence
2. Enter email
3. Click Submit
4. Wait for email with results

**Note**: The web server has a queue and might take longer.

---

## Summary - What You Actually Need To Do

### Minimum Steps:

1. **Open**: https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb

2. **Find** the cell with `query_sequence = '...'`

3. **Replace** the sequence with yours (from the file I generated)

4. **Click**: Runtime → Run all

5. **Wait**: ~30 minutes

6. **Download**: The file ending in `_relaxed_rank_001_*.pdb`

7. **Done!**

### That's It!

Don't worry about settings - the defaults work great for most cases!

---

## If You Want to See/Change Advanced Settings

Look for a cell labeled something like:

```
#@title Advanced settings
```

Click the ▼ arrow to expand it and you'll see the settings I mentioned earlier.

**But again - you usually don't need to change anything!**

---

## Troubleshooting

**Can't find where to paste sequence?**
- Look for the FIRST cell that has `query_sequence =`
- It's usually in the first 2-3 cells

**Confused by the code?**
- Don't worry about understanding the code
- Just replace the text between the quotes with your sequence

**Settings not visible?**
- That's normal in newer versions
- The defaults are good - just run it!

**Takes a long time?**
- Yes, 30-40 minutes is normal
- Go get coffee ☕

**"Runtime disconnected"?**
- Click "Reconnect" and start over
- Free Colab has time limits (~12 hours)

---

## Quick Visual Guide

```
┌─────────────────────────────────────┐
│ ColabFold Notebook                  │
├─────────────────────────────────────┤
│ Cell 1: query_sequence = '...'      │ ← PASTE YOUR SEQUENCE HERE
│         jobname = 'test'            │ ← OPTIONALLY RENAME
├─────────────────────────────────────┤
│ Cell 2: # Download databases        │
│         [code]                      │ ← Don't touch
├─────────────────────────────────────┤
│ Cell 3: # Run AlphaFold             │
│         [code]                      │ ← Don't touch
├─────────────────────────────────────┤
│ Cell 4: # Results                   │
│         [code]                      │ ← Don't touch
└─────────────────────────────────────┘

Then: Runtime → Run all
```

---

## Need Help?

Share a screenshot of what you see and I can guide you through the exact interface you're looking at!
