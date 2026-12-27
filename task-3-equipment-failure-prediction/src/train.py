"""Train Logistic Regression, a default Random Forest and a tuned Random Forest."""
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline

from preprocessing import ROOT, build_preprocessor, load_data, prepare, split

CV = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)


def train_models(X_train, y_train):
    def pipe(model):
        return Pipeline([("prep", build_preprocessor(X_train)), ("model", model)])

    search = GridSearchCV(
        pipe(RandomForestClassifier(n_estimators=200, random_state=42)),
        {
            "model__max_depth": [6, 10, None],
            "model__min_samples_split": [2, 10, 20],
            "model__class_weight": [None, "balanced"],
        },
        scoring="f1", cv=CV, n_jobs=-1,
    )
    models = {
        "Logistic Regression": pipe(LogisticRegression(max_iter=1000, class_weight="balanced")),
        "Random Forest (default)": pipe(RandomForestClassifier(n_estimators=100, random_state=42)),
        "Random Forest (tuned)": search.fit(X_train, y_train).best_estimator_,
    }
    cv_f1 = {}
    for name, model in models.items():
        cv_f1[name] = cross_val_score(model, X_train, y_train, cv=CV, scoring="f1").mean()
        model.fit(X_train, y_train)
    # For the tuned forest this score also chose its settings, so it is slightly optimistic.
    print("Best Random Forest settings:", search.best_params_)
    return models, cv_f1


def main():
    X, y = prepare(load_data())
    X_train, X_test, y_train, y_test = split(X, y)
    models, cv_f1 = train_models(X_train, y_train)
    # Choose by cross-validation on training data; the test set stays untouched.
    best = max(cv_f1, key=cv_f1.get)
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump(models[best], ROOT / "models" / "trained_model.pkl")
    print("Saved model:", best)

    from evaluate import evaluate
    evaluate(models, cv_f1, X_train, X_test, y_train, y_test)


if __name__ == "__main__":
    main()
