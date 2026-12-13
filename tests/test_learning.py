import numpy as np
from exercises.learning import iris_experiment


def test_training_split_and_scaler_has_no_test_leakage():
    r = iris_experiment()
    assert not set(r['train']) & set(r['test'])
    assert len(r['train']) == 120 and len(r['test']) == 30
    scaler = r['model'].steps[0][1]
    np.testing.assert_allclose(scaler.mean_, r['X'][r['train']].mean(axis=0))
    assert scaler.n_samples_seen_ == 120
    assert r['accuracy'] > .85
    assert len(r['cv']) == 5 and np.isfinite(r['cv']).all()


def test_iris_reproducible():
    a, b = iris_experiment(), iris_experiment()
    np.testing.assert_array_equal(a['test'], b['test'])
    np.testing.assert_allclose(a['cv'], b['cv'])
    assert a['f1'] == b['f1']
