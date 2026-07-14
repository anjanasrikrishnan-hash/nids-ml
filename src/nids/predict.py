"""Load a trained model and score new connection records.

Usage:
    python -m nids.predict --model models/nids_model.joblib --input data/KDDTest+.txt
"""

import argparse
import joblib

from .preprocess import load_raw, make_labels


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--input", required=True)
    ap.add_argument("--mode", default="binary", choices=["binary", "category"])
    args = ap.parse_args()

    clf = joblib.load(args.model)
    df = load_raw(args.input)
    X, _ = make_labels(df, mode=args.mode)

    preds = clf.predict(X)
    n_attack = (preds != 0).sum() if args.mode == "binary" else (preds != "normal").sum()
    print(f"Scored {len(preds)} records. Flagged {n_attack} as intrusions.")
    for i, p in enumerate(preds[:10]):
        print(f"  record {i}: {'ATTACK' if p not in (0, 'normal') else 'normal'} ({p})")


if __name__ == "__main__":
    main()
