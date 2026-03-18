import requests


def map_at(lat, long, satellite=False, zoom=12, size=(400, 400)):
    base = "https://static-maps.yandex.ru/1.x/?"

    params = {
        "z": zoom,
        "size": ",".join(map(str, size)),
        "ll": ",".join(map(str, (long, lat))),
        "lang": "en_US",
        "l": "sat" if satellite else "map"
    }

    return requests.get(base, params=params)