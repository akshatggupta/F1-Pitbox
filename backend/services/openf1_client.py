import requests 

BASE_URL = "https://api.openf1.org/v1"

SESSION_KEY = None 

def get_session():
    global SESSION_KEY
    res = requests.get(f"{BASE_URL}/sessions")
    sessions = res.json()

    for s in sessions[::-1]:
        if s["session_type"] == "Race":
            SESSION_KEY = s["session_key"]
            return SESSION_KEY


def get_drivers():
    res = requests.get(f"{BASE_URL}/drivers", params = {
        "session_key": SESSION_KEY
    })
    return res.json



def get_positions():
    res = requests.get(f"{BASE_URL}/positions", params ={
        "session_key": SESSION_KEY
    })
    return res.json



def get_intervals():
    res = requests.get(f"{BASE_URL}/intervals", params ={
        "session_key": SESSION_KEY
    })
    return res.json


def get_laps():
    res = requests.get(f"{BASE_URL}/laps", params={
        "session_key": SESSION_KEY
    })
    return res.json


