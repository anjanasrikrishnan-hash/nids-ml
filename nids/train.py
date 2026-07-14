"""Train a network intrusion detection classifier on NSL-KDD.

Usage:
    python -m nids.train --train data/KDDTrain+.txt --test data/KDDTest+.txt
"""

import argparse
import joblib
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix

from .columns import CATEGORICAL_COLUMNS
from .preprocess import load_raw, make_labels, build_preprocessor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", required=True)
    ap.add_argument("--test", required=True)
    ap.add_argument("--mode", default="binary", choices=["binary", "category"])
    ap.add_argument("--out", default="models/nids_model.joblib")
    args = ap.parse_args()

    train_df = load_raw(args.train)
    test_df = load_raw(args.test)

    X_train, y_train = make_labels(train_df, mode=args.mode)
    X_test, y_test = make_labels(test_df, mode=args.mode)

    numeric_cols = [c for c in X_train.columns if c not in CATEGORICAL_COLUMNS]
    preprocessor = build_preprocessor(numeric_cols)

    # ---------------------------------------------------------------
    # TODO (yours): RandomForest is a solid, honest baseline. For the
    # portfolio, train a second model (GradientBoosting, or a small MLP)
    # and compare. Also try GridSearchCV on n_estimators / max_depth and
    # report what changed. Don't just accept these defaults blindly —
    # be able to explain WHY you picked what you picked.
    # ---------------------------------------------------------------
    clf = Pipeline([
        ("prep", preprocessor),
        ("model", RandomForestClassifier(
            n_estimators=100, max_depth=None, n_jobs=-1, random_state=42
        )),
    ])

    print("Training...")
    clf.fit(X_train, y_train)

    print("\n=== Test-set performance ===")
    y_pred = clf.predict(X_test)
    print(classification_report(y_test, y_pred))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(clf, args.out)
    print(f"\nModel saved -> {args.out}")


if __name__ == "__main__":
    main()
