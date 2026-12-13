import numpy as np
import pytest
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from exercises.regression import simple_ols, multiple_ols, regression_metrics


def test_book_advertising_exact_coefficients():
    x = np.array([7, 11, 15, 22, 26, 28, 31])
    y = np.array([223, 215, 233, 264, 305, 316, 320])
    intercept, slope = simple_ols(x, y)
    np.testing.assert_allclose([intercept, slope], [171.72, 4.814], atol=1e-10)
    model = LinearRegression().fit(x[:, None], y)
    np.testing.assert_allclose(intercept + slope*x, model.predict(x[:, None]))


def test_multiple_ols_recovers_coefficients_and_singular_predictions():
    X = np.random.default_rng(42).normal(size=(30, 2))
    y = 5 + X @ np.array([2, -3])
    np.testing.assert_allclose(multiple_ols(X, y), [5, 2, -3])
    X = np.column_stack([X[:, 0], 2*X[:, 0]])
    beta = multiple_ols(X, y)
    prediction = np.column_stack([np.ones(len(X)), X]) @ beta
    np.testing.assert_allclose(prediction, LinearRegression().fit(X,y).predict(X))


def test_metrics_hand_calculation_and_negative_r2():
    m = regression_metrics([1,2,3], [1,2,5])
    assert m['mse'] == pytest.approx(4/3)
    assert m['mae'] == pytest.approx(2/3)
    assert m['rmse'] == pytest.approx(np.sqrt(4/3))
    assert m['r2'] == pytest.approx(-1)
    assert m['r2'] == r2_score([1,2,3], [1,2,5])
    assert regression_metrics([2,2], [2,2])['r2'] == 1
    assert regression_metrics([2,2], [1,1])['r2'] == 0


@pytest.mark.parametrize('x,y', [([1,1],[2,3]),([1,2],[2]),([1,np.nan],[2,3])])
def test_invalid_simple_ols(x,y):
    with pytest.raises(ValueError):
        simple_ols(x,y)
