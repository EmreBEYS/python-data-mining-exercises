import numpy as np
import pytest

def test_broadcast_and_dot():
    a=np.array([1,2,3]); b=np.array([[4],[5],[6]])
    assert (a*b).tolist()==[[4,8,12],[5,10,15],[6,12,18]]
    assert (a@b).item()==32

def test_copy_view():
    a=np.arange(6)
    view=a[1:3]; copied=a.copy()
    view[0]=99
    assert a[1]==99 and copied[1]==1
    assert not np.shares_memory(a,copied)

def test_mask_and_reshape():
    a=np.arange(12).reshape(3,4)
    assert a[a%3==0].tolist()==[0,3,6,9]
    with pytest.raises(ValueError): a.reshape(5,3)

def test_array_roundtrip(tmp_path):
    a=np.array([[1.25,2.5],[3.75,4]])
    np.save(tmp_path/'array.npy',a)
    np.savetxt(tmp_path/'array.csv',a,delimiter=',')
    assert np.array_equal(np.load(tmp_path/'array.npy',allow_pickle=False),a)
    assert np.allclose(np.loadtxt(tmp_path/'array.csv',delimiter=','),a)
