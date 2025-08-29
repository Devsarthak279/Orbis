import requests
from requests.auth import HTTPBasicAuth

VLC_PASSWORD = "1234"
VLC_URL = "http://localhost:8080/requests/status.json"

def control_vlc(action, value=None):
    auth = HTTPBasicAuth('', VLC_PASSWORD)
    params = {"command": action}
    if value:
        params["val"] = value

    response = requests.get(VLC_URL, auth=auth, params=params)
    if response.status_code == 200:
        print(f"Command executed: {action} {value if value else ''}")
    else:
        print("Error:", response.text)


def map_to_vlc_action(parsed_action):
    mapping = {
        "play": "pl_play",
        "pause": "pl_pause",
        "next": "pl_next",
        "previous": "pl_previous",
        "stop": "pl_stop",
        "seek": "seek",
        "volume": "volume",
        "fullscreen" : "fullscreen"
    }
    return mapping.get(parsed_action, None)
    