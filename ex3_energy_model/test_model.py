from model import energy
from pytest import raises
def test_float():
    with raises(TypeError):
        energy([1.0,2,3.5])
def test_negative():
    with raises(ValueError):
        energy([1,-1,5])
def test_dim():
    with raises(ValueError):
        energy([[1,2,3],[1,4,6,7]])
def test_0():
    densities=([],[0],[0,0,0])
    for density in densities:
        assert energy(density)==0
def test_normal():
    assert energy([0,1,5,8])==76
