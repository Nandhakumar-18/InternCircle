"""Shared feature contract for training and serving the Project 4 model."""
from dataclasses import dataclass
from math import isfinite
from numbers import Real
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model.joblib"
FEATURES = ["pclass", "sex", "age", "fare"]
SEX_CODES = {"Female": 1, "Male": 0}
CLASSES = {"First": 1, "Second": 2, "Third": 3}


def load_pipeline(path=MODEL_PATH):
    # Load only the project's own artifact. Never load user-provided pickle files.
    model = joblib.load(path)
    if (list(model.feature_names_in_) != FEATURES or list(model.classes_) != [0, 1]
            or model[-1].get_depth() != 4):
        raise ValueError("The saved classifier does not match the expected model.")
    return model


def valid_number(value, low, high):
    return (isinstance(value, Real) and not isinstance(value, bool)
            and isfinite(value) and low <= value <= high)


def passenger_frame(ticket, sex, age, fare):
    if not isinstance(ticket, str) or ticket not in CLASSES:
        raise ValueError("Choose first, second or third class.")
    if not isinstance(sex, str) or sex not in SEX_CODES:
        raise ValueError("Select a recorded sex from the two available options.")
    if not valid_number(age, 1, 80):
        raise ValueError("Choose an age between 1 and 80 years.")
    if not valid_number(fare, 0, 512):
        raise ValueError("Choose a fare between £0 and £512.")
    return pd.DataFrame([[CLASSES[ticket], SEX_CODES[sex], age, fare]], columns=FEATURES)


@dataclass(frozen=True)
class Estimate:
    probability: float
    survivors: int
    count: int


def estimate(model, frame):
    probability = float(model.predict_proba(frame)[0, 1])
    # The final node contains the training cases that followed the same rules.
    tree = model[-1]
    leaf = tree.apply(model[:-1].transform(frame))[0]
    count = int(tree.tree_.n_node_samples[leaf])
    return Estimate(probability, round(probability * count), count)
