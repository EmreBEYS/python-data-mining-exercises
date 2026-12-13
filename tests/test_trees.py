import numpy as np
import pytest
from exercises.trees import entropy,gini,information_gain,golf_frame,golf_tree


def test_book_entropy_and_gini_exact_values():
    assert entropy([3,2,1]) == pytest.approx(1.4591479170272448)
    assert entropy([9,5]) == pytest.approx(.9402859586706311)
    assert gini([9,5]) == pytest.approx(90/196)
    assert entropy([5,0]) == 0 and gini([5,0]) == 0
    assert entropy([0,0]) == 0


def test_weather_information_gain_and_pure_split():
    data = golf_frame()
    assert information_gain(data.play,data.weather) == pytest.approx(.24674981977443933)
    assert information_gain(data.play,data.play) == pytest.approx(entropy([9,5]))
    assert information_gain(data.play,['all']*14) == pytest.approx(0)


def test_tree_root_impurity_fit_and_pruning():
    data=golf_frame(); X=data.drop(columns='play')
    model=golf_tree(); tree=model.steps[-1][1]
    assert tree.tree_.impurity[0] == pytest.approx(entropy([9,5]))
    np.testing.assert_array_equal(model.predict(X),data.play)
    bounded=golf_tree(max_depth=2).steps[-1][1]
    assert bounded.get_depth() <= 2
    assert bounded.tree_.node_count < tree.tree_.node_count
    pruned=golf_tree(ccp_alpha=.5).steps[-1][1]
    assert pruned.tree_.node_count < tree.tree_.node_count


@pytest.mark.parametrize('counts', [[-1,2],[np.nan,1]])
def test_invalid_counts(counts):
    with pytest.raises(ValueError): entropy(counts)
