"""Rebuild the exact Project 4 depth-4 pipeline, using the same training rows."""
import hashlib

import joblib
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier

from predictor import FEATURES, MODEL_PATH, ROOT, SEX_CODES, load_pipeline


def training_data():
    source = ROOT / "data" / "titanic.csv"
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != "81787d320d7f7b03df935e91de8bd19e11d45c5bbcab86ef4d4a76dc91b7d4f2":
        raise ValueError("Use the original Project 4 titanic.csv file.")
    df = pd.read_csv(source)
    X = df[FEATURES].copy()
    X["sex"] = X.sex.str.title().map(SEX_CODES)
    y = df.survived
    return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


def train():
    X_train, X_test, y_train, y_test = training_data()
    model = make_pipeline(SimpleImputer(strategy="median"),
                          DecisionTreeClassifier(max_depth=4, random_state=42))
    model.fit(X_train, y_train)
    correct = int((model.predict(X_test) == y_test).sum())
    if (len(X_train), len(X_test), correct) != (712, 179, 139):
        raise ValueError("The evaluation did not reproduce Project 4. Check the data and libraries.")
    joblib.dump(model, MODEL_PATH, compress=3, protocol=5)
    restored = load_pipeline()
    assert (restored.predict_proba(X_test) == model.predict_proba(X_test)).all()
    print(f"Saved {MODEL_PATH.name}. Training rows {len(X_train)}, test accuracy {correct}/{len(X_test)}.")


if __name__ == "__main__":
    train()
