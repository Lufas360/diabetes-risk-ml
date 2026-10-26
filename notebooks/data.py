"""Shared data loading, partitioning and preprocessing for the project notebooks."""
from pathlib import Path

import kagglehub
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

TARGET = 'diabetes_risk'
CLASSES = ['Low', 'Moderate', 'High']
CLASS_COLORS = ['#2a78d6', '#eb6834', '#1baf7a']  # fixed per class across every plot

NUMERIC = [
    'age', 'bmi', 'hours_sleep_per_night', 'stress_level', 'fasting_blood_sugar', 'hba1c_level',
    'blood_pressure_systolic', 'blood_pressure_diastolic', 'waist_circumference_cm',
]
# Categories with a natural order, listed low -> high
ORDINAL = {
    'family_history_diabetes': ['No', 'Yes'],
    'physical_activity_level': ['Sedentary', 'Moderate', 'Active'],
    'smoking_status': ['Never', 'Former', 'Current'],
    'income_bracket': ['Low', 'Middle', 'High'],
}
# alcohol_consumption is nominal so its (not-at-random) missingness becomes its own 'Missing' category
NOMINAL = ['gender', 'city', 'diet_type', 'alcohol_consumption']

TEST_SEED = 42


def load_data():
    """Return features X and the target y encoded as 0=Low, 1=Moderate, 2=High."""
    path = Path(kagglehub.dataset_download('mansiaggarwal88/diabetes-risk-prediction')) / 'diabetes_risk.csv'
    X = pd.read_csv(path, index_col='patient_id')
    y = X.pop(TARGET).map({c: i for i, c in enumerate(CLASSES)})
    return X, y


def split_data(X, y, seed=0, test_size=0.2, val_size=0.2):
    """Stratified train/validation/test split.

    The test set is always the same (TEST_SEED), so it stays untouched until the final evaluation.
    `seed` only reshuffles train/validation, which gives the repeated runs needed for mean/std results.
    """
    X_dev, X_test, y_dev, y_test = train_test_split(
        X, y, test_size=test_size, stratify=y, random_state=TEST_SEED)
    X_train, X_val, y_train, y_val = train_test_split(
        X_dev, y_dev, test_size=val_size / (1 - test_size), stratify=y_dev, random_state=seed)
    return X_train, X_val, X_test, y_train, y_val, y_test


def make_preprocessor(columns=None):
    """Impute, encode and standardise the given columns (all features by default). Fit on training data only."""
    keep = lambda cols: [c for c in cols if columns is None or c in columns]
    ordinal = keep(ORDINAL)
    return ColumnTransformer([
        ('num', StandardScaler(), keep(NUMERIC)),
        ('ord', make_pipeline(
            SimpleImputer(strategy='most_frequent'),
            OrdinalEncoder(categories=[ORDINAL[c] for c in ordinal]),
            StandardScaler()), ordinal),
        ('nom', make_pipeline(
            SimpleImputer(strategy='constant', fill_value='Missing'),
            OneHotEncoder(handle_unknown='ignore', sparse_output=False)), keep(NOMINAL)),
    ], verbose_feature_names_out=False)


def encode_ordinal(X):
    """Numeric view of X for statistics (KW, ROC-AUC, correlation): ordinal columns mapped to ranks, NaN kept."""
    return X[NUMERIC].assign(**{c: X[c].map({v: i for i, v in enumerate(cats)}) for c, cats in ORDINAL.items()})
