import numpy as np
import pandas as pd
import pytest
from exercises.classification import sigmoid, synthetic_credit, credit_experiment


def test_sigmoid_symmetry_extremes_and_midpoint():
    z = np.array([-1000,-2,0,2,1000.])
    with np.errstate(over='raise'):
        p = sigmoid(z)
    assert p[0] == 0 and p[-1] == 1 and p[2] == .5
    np.testing.assert_allclose(p,1-sigmoid(-z))
    assert np.all(np.diff(p) >= 0)


def test_credit_confusion_metrics_and_probabilities():
    r = credit_experiment()
    tn,fp,fn,tp = r['confusion'].ravel()
    assert r['confusion'].sum() == len(r['y_test']) == 75
    assert r['metrics']['accuracy'] == pytest.approx((tp+tn)/75)
    assert r['metrics']['precision'] == pytest.approx(tp/(tp+fp))
    assert r['metrics']['recall'] == pytest.approx(tp/(tp+fn))
    assert r['metrics']['f1'] == pytest.approx(2*tp/(2*tp+fp+fn))
    assert r['metrics']['auc'] > .7
    fpr,tpr,_ = r['roc']
    assert np.all(np.diff(fpr) >= 0) and np.all(np.diff(tpr) >= 0)
    assert not set(r['train'].index) & set(r['test'].index)
    scaler = r['model'].steps[0][1].named_transformers_['numeric']
    np.testing.assert_allclose(scaler.mean_,r['train'][['age','salary']].mean())


def test_credit_reproducible_and_unknown_category():
    pd.testing.assert_frame_equal(synthetic_credit(),synthetic_credit())
    r=credit_experiment()
    unseen=r['test'].iloc[:1].copy()
    unseen['sex']='Bilinmiyor'
    assert np.isfinite(r['model'].predict_proba(unseen)).all()
