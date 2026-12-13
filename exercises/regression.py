"""En küçük kareler ve matematiksel regresyon ölçütleri."""
import numpy as np


def simple_ols(x, y):
    """Merkezlenmiş toplamlarla (sabit, eğim) hesapla."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if x.ndim != 1 or y.shape != x.shape or len(x) < 2:
        raise ValueError('En az iki eşleşen tek boyutlu gözlem gerekir')
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('Sonlu sayılar gerekir')
    centered = x - x.mean()
    denominator = centered @ centered
    if denominator == 0:
        raise ValueError('Sabit x için eğim tanımlı değildir')
    slope = centered @ (y - y.mean()) / denominator
    return float(y.mean() - slope * x.mean()), float(slope)


def multiple_ols(X, y):
    """SVD tabanlı lstsq; ilk katsayı sabit terimdir."""
    X, y = np.asarray(X, dtype=float), np.asarray(y, dtype=float)
    if X.ndim != 2 or y.shape != (len(X),) or not len(X):
        raise ValueError('X matrisi ve eşleşen y vektörü gerekir')
    if not np.isfinite(X).all() or not np.isfinite(y).all():
        raise ValueError('Sonlu sayılar gerekir')
    design = np.column_stack([np.ones(len(X)), X])
    return np.linalg.lstsq(design, y, rcond=None)[0]


def regression_metrics(y, prediction):
    """MSE, MAE, RMSE, R²; sabit hedefte sklearn force_finite sözleşmesi."""
    y, prediction = np.asarray(y, dtype=float), np.asarray(prediction, dtype=float)
    if y.ndim != 1 or prediction.shape != y.shape or len(y) < 2:
        raise ValueError('En az iki eşleşen değer gerekir')
    if not np.isfinite(y).all() or not np.isfinite(prediction).all():
        raise ValueError('Sonlu sayılar gerekir')
    error = y - prediction
    mse = np.mean(error ** 2)
    total = np.sum((y - y.mean()) ** 2)
    r2 = 1 - np.sum(error ** 2) / total if total else float(mse == 0)
    return dict(mse=float(mse), mae=float(np.mean(np.abs(error))), rmse=float(np.sqrt(mse)), r2=float(r2))
