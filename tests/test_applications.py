from unittest.mock import patch
import numpy as np
import pandas as pd
import pytest
from exercises.applications import (synthetic_diabetes,synthetic_series,
                                    tabular_experiment,temporal_experiment)


@pytest.fixture(scope='module')
def experiments():
    # Veri/model yürütmesi internet bağlantısı olmadan tamamlanabilmeli.
    with patch('socket.create_connection',side_effect=AssertionError('Ağ erişimi yasak')):
        return tabular_experiment(),temporal_experiment()


def test_synthetic_data_reproducible_and_explicit_schema():
    pd.testing.assert_frame_equal(synthetic_diabetes(),synthetic_diabetes())
    pd.testing.assert_frame_equal(synthetic_series(),synthetic_series())
    frame=synthetic_diabetes()
    assert frame.shape == (240,9) and set(frame.Outcome) == {0,1}
    assert (frame.Glucose==0).sum() == 24


def test_tabular_holdout_imputation_and_selection(experiments):
    r,_=experiments
    assert not set(r['train'].index) & set(r['test'].index)
    assert len(r['train'])==180 and len(r['test'])==60
    np.testing.assert_allclose(r['model'].steps[0][1].statistics_,np.nanmedian(r['train'],axis=0))
    assert r['chosen'] == max(r['cv'],key=r['cv'].get)
    assert r['cv']['dummy'] == .5
    assert r['metrics']['auc'] > .6


def test_temporal_cv_never_trains_on_future(experiments):
    _,r=experiments
    assert r['train'].index.max() < r['test'].index.min()
    for train,test in r['splits']:
        assert train.max() < test.min()
        assert r['train'].index[train].max() < r['train'].index[test].min()
    assert r['chosen'] == min(r['cv'],key=r['cv'].get)
    assert np.isfinite(r['prediction']).all()


def test_lag_features_are_observed_past_and_baseline_is_honest(experiments):
    _,r=experiments
    features=pd.concat([r['train'],r['test']])
    for lag in [1,7]:
        previous=r['series'].value.shift(lag).loc[features.index]
        np.testing.assert_allclose(features[f'lag{lag}'],previous)
    expected=np.mean((r['y_test'].to_numpy()-r['test'].lag1.to_numpy())**2)
    assert r['baseline']['mse'] == pytest.approx(expected)
    assert r['metrics']['rmse'] >= 0
