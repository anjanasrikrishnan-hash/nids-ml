# Network Intrusion Detection System (ML / NSL-KDD)

A machine-learning intrusion detection system that classifies network
connection records as **normal** or **attack** using the NSL-KDD dataset.
Built with scikit-learn.

> **Honest note for reviewers:** this repo ships as a working scaffold.
> The data pipeline, training loop, and evaluation are complete and run
> out of the box. Two areas are intentionally left as marked `TODO`s for
> the author to implement (feature engineering + model comparison) —
> see those sections below. Check the commit history to see that work.

## What it does

- Loads NSL-KDD (41 features per connection record)
- Preprocesses: scales numeric features, one-hot encodes categoricals
  (`protocol_type`, `service`, `flag`)
- Trains a Random Forest baseline
- Supports **binary** (normal vs attack) or **5-class** (normal + DoS /
  Probe / R2L / U2R) classification
- Evaluates on the held-out test set and saves the model

## Project layout

```
nids-ml/
├── src/nids/
│   ├── columns.py       # NSL-KDD schema + attack-family mapping
│   ├── preprocess.py    # loading, labeling, feature pipeline
│   ├── train.py         # training + evaluation entry point
│   └── predict.py       # score new records with a saved model
├── data/                # synthetic sample; swap in real NSL-KDD
├── models/              # saved .joblib models (gitignored)
├── requirements.txt
└── README.md
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cd src
# Binary classification (normal vs attack):
python -m nids.train --train ../data/KDDTrain+.txt --test ../data/KDDTest+.txt

# 5-class (attack families):
python -m nids.train --train ../data/KDDTrain+.txt --test ../data/KDDTest+.txt --mode category

# Score records with the saved model:
python -m nids.predict --model models/nids_model.joblib --input ../data/KDDTest+.txt
```

The repo includes a tiny **synthetic** sample so this runs immediately.
For real results, download NSL-KDD (see `data/README.md`) and drop the
real files in `data/`.

## Your work goes here (the parts that make it yours)

Two `TODO` blocks are marked in the code. Do at least one of each and
record the results below:

**1. Feature engineering** (`preprocess.py`)
- Drop `num_outbound_cmds` (zero variance)
- Log-transform skewed `src_bytes` / `dst_bytes`
- Handle the ~70-category `service` column smartly

**2. Model comparison** (`train.py`)
- Add a second model (GradientBoosting / MLP)
- Tune with GridSearchCV
- Report the accuracy delta

### Results (fill this in)

| Setup | Test accuracy | Notes |
|-------|---------------|-------|
| RandomForest baseline (binary) | _run it_ | |
| + your feature engineering | | |
| + tuned / alt model | | |

> Expect a train-test gap on real NSL-KDD (high train accuracy, ~75–78%
> test). That gap is a known property of the dataset — the test set
> contains attack types absent from training. Being able to explain
> *why* is more impressive than the number itself.

## License

MIT — do what you want, but if this is portfolio work, make the TODO
commits genuinely yours.
