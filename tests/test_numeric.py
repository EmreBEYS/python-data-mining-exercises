import math
import numpy as np
import pytest
from scipy.spatial import distance
from exercises.numeric import mean,variance,minkowski,cosine,minmax,zscore

def test_book_variance():
    values=[30,36,47,50,52,52,56,60,63,70,70,110]
    assert mean(values)==58
    assert variance(values)==pytest.approx(4550/12)
    assert variance(values,1)==pytest.approx(4550/11)

@pytest.mark.parametrize('p',[1,2,3,float('inf')])
def test_distance(p):
    assert minkowski([30,4000],[28,3500],p)==pytest.approx(distance.minkowski([30,4000],[28,3500],p))

def test_document_correction():
    a=[0,1,1,0,0,0,1,1,1]
    b=[1,0,1,0,0,0,1,1,1]
    assert cosine(a,b)==pytest.approx(.8)

def test_scaling():
    assert minmax([2,4,6])==[0,.5,1]
    assert np.allclose(zscore([2,4,6]),[-math.sqrt(1.5),0,math.sqrt(1.5)])
    assert minmax([4,4])==zscore([4,4])==[0,0]

@pytest.mark.parametrize('operation',[lambda:mean([]),lambda:variance([1],1),lambda:minkowski([1],[1,2]),lambda:minkowski([1],[2],.5),lambda:cosine([0],[1])])
def test_invalid_inputs(operation):
    with pytest.raises(ValueError): operation()
