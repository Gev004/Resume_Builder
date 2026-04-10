import requests
from .ml_matching import make_query

def search_remotive(query: str):
    querys = make_query(query)
    url = "https://remotive.com/api/remote-jobs"
    params = {"search": querys}
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()
    return data.get("jobs", [])