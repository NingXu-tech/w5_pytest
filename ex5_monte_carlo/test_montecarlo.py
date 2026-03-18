from unittest.mock import MagicMock, Mock
from montecarlo import MonteCarlo


def test_accept_change_when_energy_decreases():
    energy = MagicMock(return_value=1.0)
    mc = MonteCarlo(energy, [1, 1, 1], temperature=1.0)

    assert mc.accept_change(5.0,10.0) is True
    assert mc.accept_change(10.0, 10.0) is True