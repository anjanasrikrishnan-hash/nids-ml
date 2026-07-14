# Data

This folder ships with a **small synthetic sample** (`KDDTrain+.txt`,
`KDDTest+.txt`) so the pipeline runs immediately after clone.

To train on the real dataset, download the actual NSL-KDD files and
replace these:

- Source: https://www.unb.ca/cic/datasets/nsl.html
- Files you want: `KDDTrain+.txt` and `KDDTest+.txt`
- Drop them here (same filenames) and re-run training.

The synthetic sample is random noise — it exists only to prove the
plumbing works. Do not report metrics from it.
