from unittest.mock import MagicMock
from derivative import partial_derivative
def test_derivative():
    func=MagicMock(side_effect=[1.0,2.0])
    result=partial_derivative(func,[0,0],1)
    func.assert_any_call([0,0])
    func.assert_any_call([0,1.0])
    assert result==1.0
