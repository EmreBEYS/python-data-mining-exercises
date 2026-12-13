"""Özgün kredi ikamesi üzerinde sızıntısız lojistik regresyon."""
import numpy as np
import pandas as pd
from scipy.special import expit
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score, roc_curve)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def sigmoid(z):
    """Taşmaya dayanıklı lojistik fonksiyon."""
    return expit(np.asarray(z, dtype=float))


def synthetic_credit(seed=42, size=300):
    """Kitabın şemasına benzer, tamamen kurgusal eğitim verisi."""
    if size < 20:
        raise ValueError('En az 20 örnek gerekir')
    rng = np.random.default_rng(seed)
    age = rng.integers(18, 66, size)
    salary = rng.integers(2000, 20000, size)
    sex = rng.choice(['Kadın', 'Erkek'], size)
    probability = sigmoid((salary-10000)/2500 + (age-40)/20)
    outcome = rng.binomial(1, probability)
    return pd.DataFrame(dict(sex=sex, age=age, salary=salary, credit=outcome))


def credit_experiment(seed=42):
    frame = synthetic_credit(seed)
    X, y = frame.drop(columns='credit'), frame.credit
    Xtr, Xte, ytr, yte = train_test_split(X,y,test_size=.25,random_state=seed,stratify=y)
    preprocessing = ColumnTransformer([
        ('numeric', StandardScaler(), ['age','salary']),
        ('category', OneHotEncoder(handle_unknown='ignore'), ['sex'])])
    model = make_pipeline(preprocessing, LogisticRegression(max_iter=1000,random_state=seed))
    model.fit(Xtr,ytr)
    probabilities = model.predict_proba(Xte)[:,list(model.classes_).index(1)]
    prediction = (probabilities >= .5).astype(int)
    metrics = dict(accuracy=accuracy_score(yte,prediction),
                   precision=precision_score(yte,prediction,zero_division=0),
                   recall=recall_score(yte,prediction,zero_division=0),
                   f1=f1_score(yte,prediction,zero_division=0),
                   auc=roc_auc_score(yte,probabilities))
    return dict(model=model,train=Xtr,test=Xte,y_test=yte,probabilities=probabilities,
                prediction=prediction,metrics=metrics,
                confusion=confusion_matrix(yte,prediction,labels=[0,1]),
                roc=roc_curve(yte,probabilities))
