"""Öğretici Lloyd K-Means: merkez güncelleme ve boş küme yönetimi."""
import numpy as np


def manual_kmeans(X, k, *, seed=42, init=None, max_iter=100, tol=1e-9):
    """Tek başlangıçlı K-Means; boş merkez korunur, inertia geçmişi döner.

    max_iter sınırında etiketler son merkezlere en yakın atamalardır;
    converged=False ise merkez/üyelik sabit noktasına ulaşıldığı iddia edilmez.
    """
    X = np.asarray(X,dtype=float)
    if X.ndim != 2 or not len(X) or not X.shape[1] or not np.isfinite(X).all():
        raise ValueError('Sonlu ve boş olmayan iki boyutlu X gerekir')
    if not isinstance(k,(int,np.integer)) or not 1 <= k <= len(X) or max_iter < 1 or tol < 0:
        raise ValueError('Geçersiz k, max_iter veya tol')
    centers = X[np.random.default_rng(seed).choice(len(X),k,replace=False)].copy() if init is None else np.asarray(init,dtype=float).copy()
    if centers.shape != (k,X.shape[1]) or not np.isfinite(centers).all():
        raise ValueError('Başlangıç merkezleri (k,p) boyutunda olmalı')
    def assign(current):
        return np.argmin(np.sum((X[:,None,:]-current[None,:,:])**2,axis=2),axis=1)
    labels = assign(centers)
    history = [float(np.sum((X-centers[labels])**2))]
    converged = False
    for iteration in range(1,max_iter+1):
        updated = centers.copy()
        for group in range(k):
            members = X[labels == group]
            if len(members):
                updated[group] = members.mean(axis=0)
        labels = assign(updated)
        history.append(float(np.sum((X-updated[labels])**2)))
        shift = np.linalg.norm(updated-centers)
        centers = updated
        if shift <= tol:
            converged = True
            break
    return dict(centers=centers,labels=labels,inertia=history[-1],history=np.array(history),iterations=iteration,converged=converged)
