import requests
from webmap import map_at
from unittest.mock import patch

def test_para():
    with patch.object(requests,"get")as mock_get:
        map_at(51,0)
    mock_get.assert_called_with(
        "https://static-maps.yandex.ru/1.x/?",
        params={
            "z":12,
            "size":"400,400",
            "ll":"0,51",
            "lang":"en_US",
            "l":"map",
        },
    )