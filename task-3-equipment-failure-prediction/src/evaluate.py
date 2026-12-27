"""Metrics, comparison tables, overfitting check and plots."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score, confusion_matrix,
                             f1_score, precision_score, recall_score)

from preprocessing import ROOT

OUT = ROOT / "outputs"


def evaluate(models, cv_f1, X_train, X_test, y_train, y_test):
    OUT.mkdir(exist_ok=True)
    rows, fit_rows = [], []
    fig, axes = plt.subplots(1, len(models), figsize=(5 * len(models), 4), squeeze=False)

    for ax, (name, model) in zip(axes[0], models.items()):
        pred = model.predict(X_test)
        tn, fp, fn, tp = confusion_matrix(y_test, pred, labels=[0, 1]).ravel()
        rows.append({
            "Model": name,
            "Accuracy": accuracy_score(y_test, pred),
            "Precision": precision_score(y_test, pred, zero_division=0),
            "Recall": recall_score(y_test, pred, zero_division=0),
            "F1-score": f1_score(y_test, pred, zero_division=0),
            "False alarms": fp,
            "Missed failures": fn,
        })
        train_f1 = f1_score(y_train, model.predict(X_train))
        test_f1 = rows[-1]["F1-score"]
        fit_rows.append({"Model": name, "Train F1": train_f1, "CV F1": cv_f1[name],
                         "Test F1": test_f1, "Train-test gap": train_f1 - test_f1})
        ConfusionMatrixDisplay.from_predictions(
            y_test, pred, labels=[0, 1], display_labels=["No failure", "Failure"],
            ax=ax, colorbar=False, cmap="Blues")
        ax.set_title(name)

    fig.tight_layout()
    fig.savefig(OUT / "confusion_matrix.png", dpi=150)
    plt.close(fig)

    comparison = pd.DataFrame(rows).round(4)
    overfit = pd.DataFrame(fit_rows).round(4)
    comparison.to_csv(OUT / "model_comparison.csv", index=False)
    overfit.to_csv(OUT / "overfitting.csv", index=False)

    # Same method for every model, so the importances are comparable.
    importance = pd.DataFrame({
        name: permutation_importance(m, X_test, y_test, scoring="f1", n_repeats=10,
                                     random_state=42).importances_mean
        for name, m in models.items()
    }, index=X_test.columns).round(4)
    importance.to_csv(OUT / "feature_importance.csv")

    print("\n", comparison.to_string(index=False))
    print("\n", overfit.to_string(index=False))
    print("\n", importance.to_string())
    return comparison, overfit, importance
