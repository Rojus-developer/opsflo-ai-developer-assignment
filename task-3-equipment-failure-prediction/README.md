# Equipment Failure Prediction

Binary classification (0 = no failure, 1 = failure) comparing Logistic Regression and Random Forest.

## Setup
1. Download the [AI4I 2020 dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) (UCI).
2. Save the CSV as `data/predictive_maintenance.csv`.
3. Run:

```bash
pip install -r requirements.txt
python src/train.py                      # trains, evaluates, writes outputs/ and models/
jupyter notebook notebooks/analysis.ipynb
```

## Approach
- **Leakage control:** `TWF, HDF, PWF, OSF, RNF` record the failure type and are dropped, as are the ID columns.
- **Features:** temperature difference, mechanical power, tool wear x torque.
- **Split:** 80/20, stratified. Scaling and encoding are fitted on training folds only.
- **Models:** Logistic Regression (balanced class weights), default Random Forest, tuned Random Forest (5-fold grid search on F1).
- **Model choice:** by cross-validated F1 on training data, not by test score.

## Results
**Data and preparation:** AI4I 2020 dataset (10,000 records, about 3.4% failures). ID columns and the
failure-type flags (TWF, HDF, PWF, OSF, RNF) were removed, the latter to prevent target leakage.
Three features were added: temperature difference, mechanical power and tool wear x torque.
The data was split 80/20 with stratification; the test set has 2,000 records, 68 of them failures.

**Model comparison (test set)**

| Model | Accuracy | Precision | Recall | F1 | False alarms | Missed failures |
|---|---|---|---|---|---|---|
| Logistic Regression | 0.859 | 0.179 | 0.882 | 0.298 | 275 | 8 |
| Random Forest (default) | 0.992 | 0.964 | 0.779 | 0.862 | 2 | 15 |
| Random Forest (tuned) | 0.993 | 0.965 | 0.809 | 0.880 | 2 | 13 |

- **Better overall:** tuned Random Forest, with the highest F1.
- **Most failures identified:** Logistic Regression (60 of 68, against 55).
- **Most false alarms:** Logistic Regression (275, against 2). Only about 18% of its alerts were real.
- **Easier to interpret:** Logistic Regression, as each input has a single coefficient.
- **Accuracy is misleading here:** always predicting "no failure" would score 96.6%.

**Overfitting**

| Model | Train F1 | CV F1 | Test F1 | Gap |
|---|---|---|---|---|
| Logistic Regression | 0.276 | 0.271 | 0.298 | -0.021 |
| Random Forest (default) | 1.000 | 0.887 | 0.862 | 0.138 |
| Random Forest (tuned) | 1.000 | 0.889 | 0.880 | 0.120 |

Both forests fit the training data perfectly, which indicates some overfitting. Tuning narrowed the
gap only slightly. CV and test scores are close, so performance on unseen data is still strong.
Logistic Regression is not overfitting; it underfits, likely because a linear boundary is too simple.

**Important features:** for the tuned forest, rotational speed, temperature difference, tool wear x
torque and mechanical power mattered most. Torque scores low on its own, probably because the
engineered features carry much of the same information.

**Conclusion:** the tuned Random Forest is recommended. If a missed failure costs far more than a
false alarm, its decision threshold should be lowered to raise recall. 

**Limitations and improvements:** the dataset is synthetic; the model still misses 13 of 68 failures.
Next steps are threshold tuning using cross-validation, stronger regularisation and gradient boosting.

## Limitations
- AI4I 2020 is synthetic, so performance on real equipment may differ.
- A random split ignores any change in machine behaviour over time.
- The 0.5 decision threshold is not tuned to real maintenance and downtime costs.

## Sample input and output
Run `python src/predict.py`.
- Inputs: `sample_inputs/samples.csv` (5 normal cases, 3 invalid ones)
- Outputs: `sample_outputs/predictions.csv`
