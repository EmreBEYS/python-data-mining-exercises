"""Sızıntısız eğitim, test ve çapraz doğrulama."""
import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def iris_experiment(seed=42):
    """Test verisini model ve ölçekleyici eğitiminden ayrı tut."""
    X, y = load_iris(return_X_y=True)
    train, test = train_test_split(np.arange(len(y)), test_size=.2, random_state=seed, stratify=y)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=seed))
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
    scores = cross_val_score(model, X[train], y[train], cv=folds, scoring='f1_macro')
    model.fit(X[train], y[train])
    prediction = model.predict(X[test])
    return dict(model=model, X=X, y=y, train=train, test=test, cv=scores,
                accuracy=accuracy_score(y[test], prediction),
                f1=f1_score(y[test], prediction, average='macro'))
