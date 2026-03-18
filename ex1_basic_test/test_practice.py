from w5_test.ex1_basic_test.practice import is_even,sqrt_nonnegative,add,reciprocal
from pytest import raises,approx
from numpy import array
from numpy.testing import assert_allclose
def test_is_even_positive():
    assert is_even(2)is True
def test_is_even_nagative():
    assert is_even(-2)is True
def test_is_odd_positive():
    assert is_even(1)is False
def test_is_even_large():
    assert is_even(100000)is True

def test_sqrt_nonnegative_positive():
    assert sqrt_nonnegative(4)==2
def test_sqrt_nonnegative_0():
    assert sqrt_nonnegative(0)==0
def test_sqrt_nonnegative_negative():
    with raises(ValueError):
        sqrt_nonnegative(-1)

def test_add_int():
    assert add(1,2)==3
def test_add_float():
    assert add(1.1,2.4)==approx(3.5)

def test_reciprocal_nagative():
    with raises(ValueError):
        reciprocal(-1)
def test_reciprocal_0():
    with raises(ValueError):
        reciprocal(0)
def test_reciprocal_positive():
    assert reciprocal(0.2)==5

def test_numpy_arrays_with_assert_allclose():
    expected = array([1.0, 2.0, 3.0])
    actual = array([1.0, 2.0000001, 2.9999999])
    assert_allclose(actual,expected,rtol=1e-6,atol=1e-8)