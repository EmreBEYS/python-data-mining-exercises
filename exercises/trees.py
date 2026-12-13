"""Safsızlık hesapları ve kitabın golf örneği."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier


def _probabilities(counts):
    counts = np.asarray(counts, dtype=float)
    if counts.ndim != 1 or not np.isfinite(counts).all() or (counts < 0).any():
        raise ValueError('Sonlu, negatif olmayan frekans vektörü gerekir')
    return counts[counts > 0] / counts.sum() if counts.sum() else np.array([])


def entropy(counts):
    p = _probabilities(counts)
    return float(-np.sum(p * np.log2(p)))


def gini(counts):
    p = _probabilities(counts)
    return float(1-p@p) if len(p) else 0.


def information_gain(labels, groups):
    labels, groups = np.asarray(labels), np.asarray(groups)
    if labels.ndim != 1 or groups.shape != labels.shape or not len(labels):
        raise ValueError('Eşleşen, boş olmayan vektörler gerekir')
    parent = entropy(np.unique(labels, return_counts=True)[1])
    weighted = 0.
    for group in np.unique(groups):
        subset = labels[groups == group]
        weighted += len(subset)/len(labels)*entropy(np.unique(subset,return_counts=True)[1])
    return parent-weighted


def golf_frame():
    """Basılı s.264, Tablo 10-1: 14 küçük sayısal gözlem."""
    return pd.DataFrame({
        'weather': ['sunny']*5 + ['cloudy']*4 + ['rainy']*5,
        'temperature': [23.9,26.7,29.4,22.2,20.6,22.2,28.3,17.8,27.2,21.7,18.3,23.9,20.,21.1],
        'humidity': [70,90,85,95,70,90,78,65,75,80,70,80,80,96],
        'wind': [1,1,0,0,0,1,0,1,0,1,1,0,0,0],
        'play': [1,0,0,0,1,1,1,1,1,0,0,1,1,1]})


def golf_tree(max_depth=None, ccp_alpha=0.):
    frame = golf_frame()
    preprocess = ColumnTransformer([('weather',OneHotEncoder(handle_unknown='ignore',sparse_output=False),['weather'])],remainder='passthrough')
    model = make_pipeline(preprocess,DecisionTreeClassifier(criterion='entropy',max_depth=max_depth,ccp_alpha=ccp_alpha,random_state=42))
    model.fit(frame.drop(columns='play'),frame.play)
    return model
