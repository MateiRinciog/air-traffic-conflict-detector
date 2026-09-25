import requests
import pandas as pd

URL = "https://opensky-network.org/api/states/all"
def data_fetch():
    params = {
        "lamin": 43.5,
        "lomin": 25.0,
        "lamax": 45.0,
        "lomax": 27.5
    }
    response = requests.get(URL, params= params, timeout= 30)
    response.raise_for_status()
    data = response.json()
    states = data["states"]
    df = pd.DataFrame(states)
    return df