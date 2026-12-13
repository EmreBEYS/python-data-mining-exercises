import numpy as np
import pytest
from sklearn.cluster import KMeans
from exercises.clustering import manual_kmeans


def test_manual_known_centers_and_sklearn_agree():
    X=np.array([[1,1],[1,2],[8,8],[8,9]],dtype=float)
    init=X[[0,2]]
    r=manual_kmeans(X,2,init=init)
    expected=KMeans(n_clusters=2,init=init,n_init=1,algorithm='lloyd',tol=1e-9,random_state=42).fit(X)
    np.testing.assert_allclose(r['centers'],[[1,1.5],[8,8.5]])
    np.testing.assert_allclose(r['centers'],expected.cluster_centers_)
    np.testing.assert_array_equal(r['labels'],expected.labels_)
    assert r['inertia'] == pytest.approx(1)
    assert r['converged'] and np.all(np.diff(r['history']) <= 1e-10)


def test_empty_clusters_and_iteration_limit_are_finite():
    X=np.zeros((4,2))
    r=manual_kmeans(X,2,init=np.zeros((2,2)))
    assert np.isfinite(r['centers']).all() and r['inertia'] == 0
    X=np.array([[0.],[1.],[9.],[10.]])
    r=manual_kmeans(X,2,init=[[0.],[1.]],max_iter=1)
    assert not r['converged'] and r['iterations'] == 1
    nearest=np.argmin(((X[:,None,:]-r['centers'][None,:,:])**2).sum(axis=2),axis=1)
    np.testing.assert_array_equal(r['labels'],nearest)


def test_manual_reproducible_objective_and_membership_means():
    X=np.random.default_rng(42).normal(size=(20,2))
    a,b=manual_kmeans(X,3),manual_kmeans(X,3)
    np.testing.assert_array_equal(a['labels'],b['labels'])
    assert np.all(np.diff(a['history']) <= 1e-10)
    for group in np.unique(a['labels']):
        np.testing.assert_allclose(a['centers'][group],X[a['labels']==group].mean(axis=0))


@pytest.mark.parametrize('k',[0,5])
def test_invalid_cluster_count(k):
    with pytest.raises(ValueError): manual_kmeans([[0],[1],[2],[3]],k)
